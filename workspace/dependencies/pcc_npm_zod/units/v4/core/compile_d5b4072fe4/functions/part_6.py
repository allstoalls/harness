# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e(state, local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4, local_t2p_l475_7e914a0058_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e, unit_2fd2b32da27f, unit_31073c9e2e5f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd0f4e714e = True
    with state._heap.frame(state, (local_t2p_l470_0dc2b312c2_0, local_t2p_l471_c83676c4ec_1, local_t2p_l472_0e053d156a_2, local_t2p_l473_c953517ffb_3, local_t2p_l474_1c07885d0b_4, local_t2p_l475_7e914a0058_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("format")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l476_ffeb3cef7b_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l476_ffeb3cef7b_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l474_1c07885d0b_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("format")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l476_ffeb3cef7b_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                value_24 = not (value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                if value_28:
                    _stmt_stack.append([])
                    try:
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_29)
                        raise _Return(value_29)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = local_t2p_l476_ffeb3cef7b_9.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l477_c38470c0d3_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l478_ae37251f97_33 = 3
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_35 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l478_ae37251f97_33
                                    value_38 = value_37 == 3
                                    value_39 = value_38
                                    if value_38:
                                        value_40 = local_t2p_l477_c38470c0d3_32
                                        value_41 = "int64"
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _storage._equal_e18b50ad06c684(value_40, value_42)
                                        value_39 = value_43
                                    if value_39:
                                        def value_44():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            try:
                                                local_t2p_l478_ae37251f97_33 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_44()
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
                                    value_45 = local_t2p_l478_ae37251f97_33
                                    value_46 = value_45 == 3
                                    value_47 = value_46
                                    if value_46:
                                        value_48 = local_t2p_l477_c38470c0d3_32
                                        value_49 = "uint64"
                                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = _storage._equal_e18b50ad06c684(value_48, value_50)
                                        value_47 = value_51
                                    if value_47:
                                        def value_52():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            try:
                                                local_t2p_l478_ae37251f97_33 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_52()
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
                                    value_53 = local_t2p_l478_ae37251f97_33
                                    value_54 = value_53 == 3
                                    if value_54:
                                        def value_55():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            try:
                                                local_t2p_l478_ae37251f97_33 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_55()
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
                                    value_56 = local_t2p_l478_ae37251f97_33
                                    value_57 = value_56 <= 0
                                    if value_57:
                                        def value_58():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_59 = local_t2p_l473_c953517ffb_3.get()
                                                        local_t2p_l479_05409d6a8c_59 = value_59
                                                        _roots.scopes[-1].append(local_t2p_l479_05409d6a8c_59)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_61 = local_t2p_l479_05409d6a8c_59
                                                        value_62 = _Cell(value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = "write"
                                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        local_t2p_l480_3616a0eccc_66 = value_66
                                                        _roots.scopes[-1].append(local_t2p_l480_3616a0eccc_66)
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l479_05409d6a8c_59
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = local_t2p_l480_3616a0eccc_66
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        local_t2p_l481_b96326ab50_72 = value_72
                                                        _roots.scopes[-1].append(local_t2p_l481_b96326ab50_72)
                                                    value_74 = local_t2p_l481_b96326ab50_72
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = local_t2p_l479_05409d6a8c_59
                                                    value_77 = _Cell(value_76)
                                                    _stmt_stack[-1].append(value_77)
                                                    value_78 = local_t2p_l480_3616a0eccc_66
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_80 = "if ("
                                                            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                                            _stmt_stack[-1].append(value_81)
                                                            value_82 = _Cell(value_81)
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = local_t2p_l475_7e914a0058_5.get()
                                                            _stmt_stack[-1].append(value_83)
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_84)
                                                            _stmt_stack[-1].append(value_85)
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_82, value_86)
                                                            _stmt_stack[-1].append(value_87)
                                                            value_88 = _Cell(value_87)
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = " < -9223372036854775808n || "
                                                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                            _stmt_stack[-1].append(value_90)
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = local_t2p_l475_7e914a0058_5.get()
                                                            _stmt_stack[-1].append(value_92)
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_93)
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = " > 9223372036854775807n) return INVALID;"
                                                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = _Cell(value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_95, value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = _Cell(value_99)
                                                            _stmt_stack[-1].append(value_100)
                                                            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_91, value_100)
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_88, value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = _roots.keep(_Vector([value_104], 1))
                                                            local_t2p_l482_951451dd01_105 = _roots.bind(_Cell(value_105))
                                                        value_107 = _roots.keep(local_t2p_l482_951451dd01_105)
                                                        value_108 = value_107
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = value_110
                                            _stmt_stack.append([])
                                            try:
                                                value_112 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_927684291c._empty_0
                                                _stmt_stack[-1].append(value_112)
                                                raise _Thrown("_exception_5b09165a362efd", value_112, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_113 = local_t2p_l478_ae37251f97_33
                                    value_114 = value_113 <= 1
                                    if value_114:
                                        def value_115():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_116 = local_t2p_l473_c953517ffb_3.get()
                                                        local_t2p_l483_22f2ebc3d5_116 = value_116
                                                        _roots.scopes[-1].append(local_t2p_l483_22f2ebc3d5_116)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_118 = local_t2p_l483_22f2ebc3d5_116
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = "write"
                                                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        local_t2p_l484_6f79ce13b2_123 = value_123
                                                        _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_123)
                                                    with _roots.heap.statement_context:
                                                        value_125 = local_t2p_l483_22f2ebc3d5_116
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = local_t2p_l484_6f79ce13b2_123
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        local_t2p_l485_5c45851d91_129 = value_129
                                                        _roots.scopes[-1].append(local_t2p_l485_5c45851d91_129)
                                                    value_131 = local_t2p_l485_5c45851d91_129
                                                    value_132 = _Cell(value_131)
                                                    _stmt_stack[-1].append(value_132)
                                                    value_133 = local_t2p_l483_22f2ebc3d5_116
                                                    value_134 = _Cell(value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = local_t2p_l484_6f79ce13b2_123
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_137 = "if ("
                                                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = _Cell(value_138)
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = local_t2p_l475_7e914a0058_5.get()
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = _Cell(value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_141)
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = _Cell(value_142)
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_139, value_143)
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = " < 0n || "
                                                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = _Cell(value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = local_t2p_l475_7e914a0058_5.get()
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell(value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = " > 18446744073709551615n) return INVALID;"
                                                            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_152, value_155)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_148, value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_145, value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = _roots.keep(_Vector([value_161], 1))
                                                            local_t2p_l486_cac44bebe9_162 = _roots.bind(_Cell(value_162))
                                                        value_164 = _roots.keep(local_t2p_l486_cac44bebe9_162)
                                                        value_165 = value_164
                                                    value_166 = _Cell(value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_166)
                                                    _stmt_stack[-1].append(value_167)
                                                    value_168 = value_167
                                            _stmt_stack.append([])
                                            try:
                                                value_169 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_927684291c._empty_0
                                                _stmt_stack[-1].append(value_169)
                                                raise _Thrown("_exception_5b09165a362efd", value_169, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_115()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_170 = local_t2p_l478_ae37251f97_33
                                    value_171 = value_170 <= 2
                                    if value_171:
                                        def value_172():
                                            nonlocal local_t2p_l478_ae37251f97_33
                                            with _roots.heap.statement_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_173 = local_t2p_l476_ffeb3cef7b_9.get()
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = _Cell(value_173)
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = value_176
                                                with _roots.heap.statement_context:
                                                    value_178 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell("ZodCompileUnsupportedError")
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_179, value_180)
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = _Cell(value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_183 = "bigint format "
                                                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = local_t2p_l476_ffeb3cef7b_9.get()
                                                            _stmt_stack[-1].append(value_186)
                                                            value_187 = _Cell(value_186)
                                                            _stmt_stack[-1].append(value_187)
                                                            value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = _Cell(value_188)
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_189)
                                                            _stmt_stack[-1].append(value_190)
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = ""
                                                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_194)
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = _Cell(value_195)
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_185, value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = _Cell(value_197)
                                                            _stmt_stack[-1].append(value_198)
                                                            value_199 = _roots.keep(_Vector([value_198], 1))
                                                            local_t2p_l487_b0a398fc1c_199 = _roots.bind(_Cell(value_199))
                                                        value_201 = _roots.keep(local_t2p_l487_b0a398fc1c_199)
                                                        value_202 = value_201
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_182, value_203)
                                                    _stmt_stack[-1].append(value_204)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_204, True)
                                        value_172()
                                    else:
                                        pass
                            except _Thrown as value_36:
                                if value_36.type_key == "_exception_5b09165a362efd":
                                    with _roots.heap.scope_context:
                                        local_t2p_l488_78b76163f2_204 = _roots.bind(_Cell(value_36.value))
                                else:
                                    raise
                        except BaseException as value_36:
                            value_35 = value_36
                        if not isinstance(value_35, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_35):
                                    pass
                            except BaseException as value_36:
                                value_35 = value_36
                        if value_35 is not None:
                            raise value_35
            _stmt_stack.append([])
            try:
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_206)
                raise _Return(value_206)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c(state, local_t2p_l998_cf72a4614e_0, local_t2p_l999_3cd42adecc_1, local_t2p_l1000_690feb8b54_2, local_t2p_l1001_6a48753693_3, local_t2p_l1002_a29de88e82_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fba2d4ab4c = True
    with state._heap.frame(state, (local_t2p_l998_cf72a4614e_0, local_t2p_l999_3cd42adecc_1, local_t2p_l1000_690feb8b54_2, local_t2p_l1001_6a48753693_3, local_t2p_l1002_a29de88e82_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l1001_6a48753693_3.get()
                        local_t2p_l1003_db9667e87b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1003_db9667e87b_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1003_db9667e87b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "write"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l1004_c427ada3bf_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1004_c427ada3bf_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1003_db9667e87b_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1004_c427ada3bf_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1005_b9cccd6e93_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1005_b9cccd6e93_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l1005_b9cccd6e93_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1003_db9667e87b_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1004_c427ada3bf_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = "if (!("
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l1002_a29de88e82_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = " instanceof Date) || Number.isNaN("
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l1002_a29de88e82_4.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = ".getTime())) return INVALID;"
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_42, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l1006_14395d4aad_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l1006_14395d4aad_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l1002_a29de88e82_4.get()
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_60)
                return value_60
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9(state, local_t2p_l1509_b53483743d_0, local_t2p_l1510_6138a3bfe8_1, local_t2p_l1511_ccf4a2c3c8_2, local_t2p_l1512_9bdb08a4b7_3, local_t2p_l1513_dfad8940a9_4, local_t2p_l1514_fb6db232c5_5, local_t2p_l1515_03dadc0f6a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9, unit_232313f05355, unit_2fd2b32da27f, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9 = True
    with state._heap.frame(state, (local_t2p_l1509_b53483743d_0, local_t2p_l1510_6138a3bfe8_1, local_t2p_l1511_ccf4a2c3c8_2, local_t2p_l1512_9bdb08a4b7_3, local_t2p_l1513_dfad8940a9_4, local_t2p_l1514_fb6db232c5_5, local_t2p_l1515_03dadc0f6a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("values")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1516_06f61a9aa2_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1516_06f61a9aa2_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("enumSet")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1517_e1e7112b94_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1517_e1e7112b94_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l1516_06f61a9aa2_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1514_fb6db232c5_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("values")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1516_06f61a9aa2_10
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                value_32 = not (value_31)
                value_33 = value_32
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                if value_36:
                    _stmt_stack.append([])
                    try:
                        value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        with _roots.heap.scope_context:
                            try:
                                value_42 = "enum schema without enumerated values"
                                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                value_44 = _Cell(value_43)
                                value_45 = _Vector([value_44], 1)
                                local_t2p_l1518_a18278d261_45 = _roots.bind(_Cell(value_45))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = _roots.keep(local_t2p_l1518_a18278d261_45)
                            value_48 = value_47
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_41, value_49)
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
                value_51 = local_t2p_l1517_e1e7112b94_14
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("addConstant")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(2.0)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                def value_59():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_59()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_60 = _roots.keep(value_59())
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_53, value_54, value_55, value_56, value_57, value_58, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_66 = local_t2p_l1513_dfad8940a9_4.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l1516_06f61a9aa2_10
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _roots.keep(_Vector([value_67, value_71], 2))
                        local_t2p_l1519_3a6d5b8c39_72 = _roots.bind(_Cell(value_72))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = _roots.keep(local_t2p_l1519_3a6d5b8c39_72)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("addConstant")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_63, value_65, value_76, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_82 = local_t2p_l1512_9bdb08a4b7_3.get()
                        local_t2p_l1520_c39725d8eb_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l1520_c39725d8eb_82)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l1520_c39725d8eb_82
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = "write"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l1521_01997123cb_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l1521_01997123cb_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l1520_c39725d8eb_82
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l1521_01997123cb_89
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                        _stmt_stack[-1].append(value_95)
                        local_t2p_l1522_212f692a1a_95 = value_95
                        _roots.scopes[-1].append(local_t2p_l1522_212f692a1a_95)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = local_t2p_l1522_212f692a1a_95
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l1520_c39725d8eb_82
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = local_t2p_l1521_01997123cb_89
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_103 = "if (!"
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l1517_e1e7112b94_14
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_105, value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = ".has("
                            value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l1515_03dadc0f6a_6.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = ")) return INVALID;"
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_116, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_113, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _roots.keep(_Vector([value_129], 1))
                            local_t2p_l1523_60ece38d42_130 = _roots.bind(_Cell(value_130))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = _roots.keep(local_t2p_l1523_60ece38d42_130)
                        value_133 = value_132
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = value_135
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l1515_03dadc0f6a_6.get()
                _stmt_stack[-1].append(value_137)
                raise _Return(value_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_138)
                raise _Return(value_138)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9(state, local_t2p_l1999_8519d420e3_0, local_t2p_l2000_20f210833c_1, local_t2p_l2001_7ef093e21e_2, local_t2p_l2002_46b133a14b_3, local_t2p_l2003_7af383778a_4, local_t2p_l2004_c38ca3cb0f_5, local_t2p_l2005_5e6587bdf0_6, local_t2p_l2006_4eeafad773_7, local_t2p_l2007_8fcd3faea7_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9, unit_232313f05355, unit_4d89f1d7a209, unit_71e806ae5b9b, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f6d86644c9 = True
    with state._heap.frame(state, (local_t2p_l1999_8519d420e3_0, local_t2p_l2000_20f210833c_1, local_t2p_l2001_7ef093e21e_2, local_t2p_l2002_46b133a14b_3, local_t2p_l2003_7af383778a_4, local_t2p_l2004_c38ca3cb0f_5, local_t2p_l2005_5e6587bdf0_6, local_t2p_l2006_4eeafad773_7, local_t2p_l2007_8fcd3faea7_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("propIsEnumerableConst")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l2008_5f870fe065_12 = value_12
                _roots.scopes[-1].append(local_t2p_l2008_5f870fe065_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("symsVar")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l2009_f670b30780_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2009_f670b30780_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("keysVar")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l2010_212b194a15_20 = value_20
                _roots.scopes[-1].append(local_t2p_l2010_212b194a15_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("iVar")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l2011_a12269e2a2_24 = value_24
                _roots.scopes[-1].append(local_t2p_l2011_a12269e2a2_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l2008_5f870fe065_12
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("addConstant")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(2.0)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                def value_34():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_34()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_28, value_29, value_30, value_31, value_32, value_33, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2003_7af383778a_4.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("Object")
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(True)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("prototype")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("propertyIsEnumerable")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_42, value_52], 2))
                        local_t2p_l2012_bae27620fb_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l2012_bae27620fb_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("addConstant")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_57, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l2009_f670b30780_16
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell("newVar")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(1.0)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                def value_71():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_71()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_72 = _roots.keep(value_71())
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_65, value_66, value_67, value_68, value_69, value_70, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                with _roots.heap.scope_context:
                    try:
                        value_78 = local_t2p_l2003_7af383778a_4.get()
                        value_79 = _Cell(value_78)
                        value_80 = _Vector([value_79], 1)
                        local_t2p_l2013_55024c2d40_80 = _roots.bind(_Cell(value_80))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_82 = _roots.keep(local_t2p_l2013_55024c2d40_80)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell("newVar")
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(True)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_75, value_77, value_84, value_85, value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l2010_212b194a15_20
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("newVar")
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(1.0)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(True)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(True)
                _stmt_stack[-1].append(value_97)
                def value_98():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_98()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_99 = _roots.keep(value_98())
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_92, value_93, value_94, value_95, value_96, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                with _roots.heap.scope_context:
                    try:
                        value_105 = local_t2p_l2003_7af383778a_4.get()
                        value_106 = _Cell(value_105)
                        value_107 = _Vector([value_106], 1)
                        local_t2p_l2014_0259681da8_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l2014_0259681da8_107)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("newVar")
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_102, value_104, value_111, value_112, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_115)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_117 = local_t2p_l2011_a12269e2a2_24
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("newVar")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(1.0)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(True)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(True)
                _stmt_stack[-1].append(value_124)
                def value_125():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_125()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_119, value_120, value_121, value_122, value_123, value_124, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                with _roots.heap.scope_context:
                    try:
                        value_132 = local_t2p_l2003_7af383778a_4.get()
                        value_133 = _Cell(value_132)
                        value_134 = _Vector([value_133], 1)
                        local_t2p_l2015_5f0ad967f0_134 = _roots.bind(_Cell(value_134))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_136 = _roots.keep(local_t2p_l2015_5f0ad967f0_134)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("newVar")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(True)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_129, value_131, value_138, value_139, value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_142)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_144 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2016_ca709060e8_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l2016_ca709060e8_144)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l2016_ca709060e8_144
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = "write"
                        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_147, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l2017_f3861869a8_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l2017_f3861869a8_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l2016_ca709060e8_144
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = local_t2p_l2017_f3861869a8_151
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_154, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l2018_b7ee36701f_157 = value_157
                        _roots.scopes[-1].append(local_t2p_l2018_b7ee36701f_157)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_159 = local_t2p_l2018_b7ee36701f_157
                    value_160 = _Cell(value_159)
                    _stmt_stack[-1].append(value_160)
                    value_161 = local_t2p_l2016_ca709060e8_144
                    value_162 = _Cell(value_161)
                    _stmt_stack[-1].append(value_162)
                    value_163 = local_t2p_l2017_f3861869a8_151
                    value_164 = _Cell(value_163)
                    _stmt_stack[-1].append(value_164)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_165 = "const "
                            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l2009_f670b30780_16
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_167, value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = " = Object.getOwnPropertySymbols("
                            value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l2004_c38ca3cb0f_5.get()
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = ");"
                            value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_182, value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_178, value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_175, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _roots.keep(_Vector([value_191], 1))
                            local_t2p_l2019_15fb981a03_192 = _roots.bind(_Cell(value_192))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_194 = _roots.keep(local_t2p_l2019_15fb981a03_192)
                        value_195 = value_194
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_160, value_162, value_164, value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = value_197
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_199 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2020_a4e788f130_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l2020_a4e788f130_199)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l2020_a4e788f130_199
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = "write"
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_202, value_205)
                        _stmt_stack[-1].append(value_206)
                        local_t2p_l2021_6c11494aa6_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l2021_6c11494aa6_206)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_208 = local_t2p_l2020_a4e788f130_199
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = local_t2p_l2021_6c11494aa6_206
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_209, value_211)
                        _stmt_stack[-1].append(value_212)
                        local_t2p_l2022_abd7266ad3_212 = value_212
                        _roots.scopes[-1].append(local_t2p_l2022_abd7266ad3_212)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_214 = local_t2p_l2022_abd7266ad3_212
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = local_t2p_l2020_a4e788f130_199
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = local_t2p_l2021_6c11494aa6_206
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_220 = "const "
                            value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                            _stmt_stack[-1].append(value_221)
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = local_t2p_l2010_212b194a15_20
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_222, value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = " = Object.getOwnPropertyNames("
                            value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l2004_c38ca3cb0f_5.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = ");"
                            value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                            _stmt_stack[-1].append(value_239)
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_237, value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_233, value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_230, value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(value_245)
                            _stmt_stack[-1].append(value_246)
                            value_247 = _roots.keep(_Vector([value_246], 1))
                            local_t2p_l2023_216a383f8e_247 = _roots.bind(_Cell(value_247))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_249 = _roots.keep(local_t2p_l2023_216a383f8e_247)
                        value_250 = value_249
                    value_251 = _Cell(value_250)
                    _stmt_stack[-1].append(value_251)
                    value_252 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_215, value_217, value_219, value_251)
                    _stmt_stack[-1].append(value_252)
                    value_253 = value_252
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_254 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2024_1b5c157ef9_254 = value_254
                        _roots.scopes[-1].append(local_t2p_l2024_1b5c157ef9_254)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l2024_1b5c157ef9_254
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = "write"
                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                        _stmt_stack[-1].append(value_259)
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                        _stmt_stack[-1].append(value_261)
                        local_t2p_l2025_8c86e5e9eb_261 = value_261
                        _roots.scopes[-1].append(local_t2p_l2025_8c86e5e9eb_261)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_263 = local_t2p_l2024_1b5c157ef9_254
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = local_t2p_l2025_8c86e5e9eb_261
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                        _stmt_stack[-1].append(value_267)
                        local_t2p_l2026_c3ce8ca4e1_267 = value_267
                        _roots.scopes[-1].append(local_t2p_l2026_c3ce8ca4e1_267)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_269 = local_t2p_l2026_c3ce8ca4e1_267
                    value_270 = _Cell(value_269)
                    _stmt_stack[-1].append(value_270)
                    value_271 = local_t2p_l2024_1b5c157ef9_254
                    value_272 = _Cell(value_271)
                    _stmt_stack[-1].append(value_272)
                    value_273 = local_t2p_l2025_8c86e5e9eb_261
                    value_274 = _Cell(value_273)
                    _stmt_stack[-1].append(value_274)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_275 = "for (let "
                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                            _stmt_stack[-1].append(value_276)
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = local_t2p_l2011_a12269e2a2_24
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = _Cell(value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_277, value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = " = 0; "
                            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                            _stmt_stack[-1].append(value_287)
                            value_288 = _Cell(value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = local_t2p_l2011_a12269e2a2_24
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_288, value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_285, value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            value_299 = " < "
                            value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l2010_212b194a15_20
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_301, value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = ".length; "
                            value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_310,))
                            _stmt_stack[-1].append(value_311)
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = local_t2p_l2011_a12269e2a2_24
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = "++) {"
                            value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                            _stmt_stack[-1].append(value_320)
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_318, value_321)
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_312, value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_309, value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_298, value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = _roots.keep(_Vector([value_329], 1))
                            local_t2p_l2027_7b6740b37e_330 = _roots.bind(_Cell(value_330))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_332 = _roots.keep(local_t2p_l2027_7b6740b37e_330)
                        value_333 = value_332
                    value_334 = _Cell(value_333)
                    _stmt_stack[-1].append(value_334)
                    value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_334)
                    _stmt_stack[-1].append(value_335)
                    value_336 = value_335
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_337 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2028_c3e23506d4_337 = value_337
                        _roots.scopes[-1].append(local_t2p_l2028_c3e23506d4_337)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_339 = local_t2p_l2028_c3e23506d4_337
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = "indented"
                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_340, value_343)
                        _stmt_stack[-1].append(value_344)
                        local_t2p_l2029_00806345f5_344 = value_344
                        _roots.scopes[-1].append(local_t2p_l2029_00806345f5_344)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_346 = local_t2p_l2028_c3e23506d4_337
                        value_347 = _Cell(value_346)
                        _stmt_stack[-1].append(value_347)
                        value_348 = local_t2p_l2029_00806345f5_344
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_347, value_349)
                        _stmt_stack[-1].append(value_350)
                        local_t2p_l2030_58e210c312_350 = value_350
                        _roots.scopes[-1].append(local_t2p_l2030_58e210c312_350)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_352 = local_t2p_l2030_58e210c312_350
                    value_353 = _Cell(value_352)
                    _stmt_stack[-1].append(value_353)
                    value_354 = local_t2p_l2028_c3e23506d4_337
                    value_355 = _Cell(value_354)
                    _stmt_stack[-1].append(value_355)
                    value_356 = local_t2p_l2029_00806345f5_344
                    value_357 = _Cell(value_356)
                    _stmt_stack[-1].append(value_357)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_358 = _Cell("")
                            _stmt_stack[-1].append(value_358)
                            value_359 = _Cell(1.0)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell("(d) => {\n        d.write(`const ${kVar} = ${keysVar}[${iVar}];`);\n        d.write(`if (${kVar} === \"__proto__\" || !${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        body(d);\n    }")
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(False)
                            _stmt_stack[-1].append(value_361)
                            value_362 = _Cell(True)
                            _stmt_stack[-1].append(value_362)
                            value_363 = local_t2p_l2004_c38ca3cb0f_5.get()
                            _stmt_stack[-1].append(value_363)
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = local_t2p_l2005_5e6587bdf0_6.get()
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell(value_365)
                            _stmt_stack[-1].append(value_366)
                            value_367 = local_t2p_l2006_4eeafad773_7.get()
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell(value_367)
                            _stmt_stack[-1].append(value_368)
                            value_369 = local_t2p_l2008_5f870fe065_12
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = local_t2p_l2010_212b194a15_20
                            value_372 = _Cell(value_371)
                            _stmt_stack[-1].append(value_372)
                            value_373 = local_t2p_l2011_a12269e2a2_24
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            def value_375(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6, argument7, argument8, argument9):
                                    return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                def clone():
                                    value_376 = capture0.get()
                                    value_377 = _storage._copy_e18b50ad06c684(value_376, True)
                                    value_378 = _Cell(value_377)
                                    value_379 = capture1.get()
                                    value_380 = _storage._copy_e18b50ad06c684(value_379, True)
                                    value_381 = _Cell(value_380)
                                    value_382 = capture2.get()
                                    value_383 = _storage._copy_e18b50ad06c684(value_382, True)
                                    value_384 = _Cell(value_383)
                                    value_385 = capture3.get()
                                    value_386 = _Cell(value_385)
                                    value_387 = capture4.get()
                                    value_388 = _Cell(value_387)
                                    value_389 = capture5.get()
                                    value_390 = _Cell(value_389)
                                    return value_375(value_378, value_381, value_384, value_386, value_388, value_390)
                                return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_186d9e7923), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_391 = _roots.keep(value_375(value_364, value_366, value_368, value_370, value_372, value_374))
                            value_392 = _Cell(value_391)
                            _stmt_stack[-1].append(value_392)
                            value_393 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_358, value_359, value_360, value_361, value_362, value_392)
                            _stmt_stack[-1].append(value_393)
                            value_394 = _Cell(value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = _roots.keep(_Vector([value_394], 1))
                            local_t2p_l2031_33834f0902_395 = _roots.bind(_Cell(value_395))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_397 = _roots.keep(local_t2p_l2031_33834f0902_395)
                        value_398 = value_397
                    value_399 = _Cell(value_398)
                    _stmt_stack[-1].append(value_399)
                    value_400 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_353, value_355, value_357, value_399)
                    _stmt_stack[-1].append(value_400)
                    value_401 = value_400
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_402 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2032_92ed1c5f80_402 = value_402
                        _roots.scopes[-1].append(local_t2p_l2032_92ed1c5f80_402)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_404 = local_t2p_l2032_92ed1c5f80_402
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = "write"
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_405, value_408)
                        _stmt_stack[-1].append(value_409)
                        local_t2p_l2033_b77441ff6e_409 = value_409
                        _roots.scopes[-1].append(local_t2p_l2033_b77441ff6e_409)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_411 = local_t2p_l2032_92ed1c5f80_402
                        value_412 = _Cell(value_411)
                        _stmt_stack[-1].append(value_412)
                        value_413 = local_t2p_l2033_b77441ff6e_409
                        value_414 = _Cell(value_413)
                        _stmt_stack[-1].append(value_414)
                        value_415 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_412, value_414)
                        _stmt_stack[-1].append(value_415)
                        local_t2p_l2034_c298b8b38f_415 = value_415
                        _roots.scopes[-1].append(local_t2p_l2034_c298b8b38f_415)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_417 = local_t2p_l2034_c298b8b38f_415
                    value_418 = _Cell(value_417)
                    _stmt_stack[-1].append(value_418)
                    value_419 = local_t2p_l2032_92ed1c5f80_402
                    value_420 = _Cell(value_419)
                    _stmt_stack[-1].append(value_420)
                    value_421 = local_t2p_l2033_b77441ff6e_409
                    value_422 = _Cell(value_421)
                    _stmt_stack[-1].append(value_422)
                    with _roots.heap.scope_context:
                        try:
                            value_423 = "}"
                            value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                            value_425 = _Cell(value_424)
                            value_426 = _Vector([value_425], 1)
                            local_t2p_l2035_adac0e9c46_426 = _roots.bind(_Cell(value_426))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_428 = _roots.keep(local_t2p_l2035_adac0e9c46_426)
                        value_429 = value_428
                    value_430 = _Cell(value_429)
                    _stmt_stack[-1].append(value_430)
                    value_431 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_418, value_420, value_422, value_430)
                    _stmt_stack[-1].append(value_431)
                    value_432 = value_431
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_433 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2036_27cc9f395a_433 = value_433
                        _roots.scopes[-1].append(local_t2p_l2036_27cc9f395a_433)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_435 = local_t2p_l2036_27cc9f395a_433
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = "write"
                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_436, value_439)
                        _stmt_stack[-1].append(value_440)
                        local_t2p_l2037_9cbfb3c1ef_440 = value_440
                        _roots.scopes[-1].append(local_t2p_l2037_9cbfb3c1ef_440)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_442 = local_t2p_l2036_27cc9f395a_433
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = local_t2p_l2037_9cbfb3c1ef_440
                        value_445 = _Cell(value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_443, value_445)
                        _stmt_stack[-1].append(value_446)
                        local_t2p_l2038_28969877e9_446 = value_446
                        _roots.scopes[-1].append(local_t2p_l2038_28969877e9_446)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_448 = local_t2p_l2038_28969877e9_446
                    value_449 = _Cell(value_448)
                    _stmt_stack[-1].append(value_449)
                    value_450 = local_t2p_l2036_27cc9f395a_433
                    value_451 = _Cell(value_450)
                    _stmt_stack[-1].append(value_451)
                    value_452 = local_t2p_l2037_9cbfb3c1ef_440
                    value_453 = _Cell(value_452)
                    _stmt_stack[-1].append(value_453)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_454 = "for (let "
                            value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                            _stmt_stack[-1].append(value_455)
                            value_456 = _Cell(value_455)
                            _stmt_stack[-1].append(value_456)
                            value_457 = local_t2p_l2011_a12269e2a2_24
                            value_458 = _Cell(value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            value_461 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_456, value_462)
                            _stmt_stack[-1].append(value_463)
                            value_464 = _Cell(value_463)
                            _stmt_stack[-1].append(value_464)
                            value_465 = " = 0; "
                            value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                            _stmt_stack[-1].append(value_466)
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = local_t2p_l2011_a12269e2a2_24
                            value_469 = _Cell(value_468)
                            _stmt_stack[-1].append(value_469)
                            value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_469)
                            _stmt_stack[-1].append(value_470)
                            value_471 = _Cell(value_470)
                            _stmt_stack[-1].append(value_471)
                            value_472 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_471)
                            _stmt_stack[-1].append(value_472)
                            value_473 = _Cell(value_472)
                            _stmt_stack[-1].append(value_473)
                            value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_467, value_473)
                            _stmt_stack[-1].append(value_474)
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_464, value_475)
                            _stmt_stack[-1].append(value_476)
                            value_477 = _Cell(value_476)
                            _stmt_stack[-1].append(value_477)
                            value_478 = " < "
                            value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                            _stmt_stack[-1].append(value_479)
                            value_480 = _Cell(value_479)
                            _stmt_stack[-1].append(value_480)
                            value_481 = local_t2p_l2009_f670b30780_16
                            value_482 = _Cell(value_481)
                            _stmt_stack[-1].append(value_482)
                            value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482)
                            _stmt_stack[-1].append(value_483)
                            value_484 = _Cell(value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_484)
                            _stmt_stack[-1].append(value_485)
                            value_486 = _Cell(value_485)
                            _stmt_stack[-1].append(value_486)
                            value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_480, value_486)
                            _stmt_stack[-1].append(value_487)
                            value_488 = _Cell(value_487)
                            _stmt_stack[-1].append(value_488)
                            value_489 = ".length; "
                            value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                            _stmt_stack[-1].append(value_490)
                            value_491 = _Cell(value_490)
                            _stmt_stack[-1].append(value_491)
                            value_492 = local_t2p_l2011_a12269e2a2_24
                            value_493 = _Cell(value_492)
                            _stmt_stack[-1].append(value_493)
                            value_494 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_493)
                            _stmt_stack[-1].append(value_494)
                            value_495 = _Cell(value_494)
                            _stmt_stack[-1].append(value_495)
                            value_496 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_495)
                            _stmt_stack[-1].append(value_496)
                            value_497 = _Cell(value_496)
                            _stmt_stack[-1].append(value_497)
                            value_498 = "++) {"
                            value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                            _stmt_stack[-1].append(value_499)
                            value_500 = _Cell(value_499)
                            _stmt_stack[-1].append(value_500)
                            value_501 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_497, value_500)
                            _stmt_stack[-1].append(value_501)
                            value_502 = _Cell(value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_491, value_502)
                            _stmt_stack[-1].append(value_503)
                            value_504 = _Cell(value_503)
                            _stmt_stack[-1].append(value_504)
                            value_505 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_488, value_504)
                            _stmt_stack[-1].append(value_505)
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_477, value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell(value_507)
                            _stmt_stack[-1].append(value_508)
                            value_509 = _roots.keep(_Vector([value_508], 1))
                            local_t2p_l2039_f8881fe749_509 = _roots.bind(_Cell(value_509))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_511 = _roots.keep(local_t2p_l2039_f8881fe749_509)
                        value_512 = value_511
                    value_513 = _Cell(value_512)
                    _stmt_stack[-1].append(value_513)
                    value_514 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_449, value_451, value_453, value_513)
                    _stmt_stack[-1].append(value_514)
                    value_515 = value_514
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_516 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2040_d7a048bb7f_516 = value_516
                        _roots.scopes[-1].append(local_t2p_l2040_d7a048bb7f_516)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_518 = local_t2p_l2040_d7a048bb7f_516
                        value_519 = _Cell(value_518)
                        _stmt_stack[-1].append(value_519)
                        value_520 = "indented"
                        value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_520,))
                        _stmt_stack[-1].append(value_521)
                        value_522 = _Cell(value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_519, value_522)
                        _stmt_stack[-1].append(value_523)
                        local_t2p_l2041_07167ea18e_523 = value_523
                        _roots.scopes[-1].append(local_t2p_l2041_07167ea18e_523)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_525 = local_t2p_l2040_d7a048bb7f_516
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = local_t2p_l2041_07167ea18e_523
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_526, value_528)
                        _stmt_stack[-1].append(value_529)
                        local_t2p_l2042_9a17d679af_529 = value_529
                        _roots.scopes[-1].append(local_t2p_l2042_9a17d679af_529)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_531 = local_t2p_l2042_9a17d679af_529
                    value_532 = _Cell(value_531)
                    _stmt_stack[-1].append(value_532)
                    value_533 = local_t2p_l2040_d7a048bb7f_516
                    value_534 = _Cell(value_533)
                    _stmt_stack[-1].append(value_534)
                    value_535 = local_t2p_l2041_07167ea18e_523
                    value_536 = _Cell(value_535)
                    _stmt_stack[-1].append(value_536)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_537 = _Cell("")
                            _stmt_stack[-1].append(value_537)
                            value_538 = _Cell(1.0)
                            _stmt_stack[-1].append(value_538)
                            value_539 = _Cell("(d) => {\n        d.write(`const ${kVar} = ${symsVar}[${iVar}];`);\n        d.write(`if (!${propIsEnumerableConst}.call(${accessor}, ${kVar})) continue;`);\n        if (onSymbol)\n            d.write(onSymbol);\n        else\n            body(d);\n    }")
                            _stmt_stack[-1].append(value_539)
                            value_540 = _Cell(False)
                            _stmt_stack[-1].append(value_540)
                            value_541 = _Cell(True)
                            _stmt_stack[-1].append(value_541)
                            value_542 = local_t2p_l2004_c38ca3cb0f_5.get()
                            _stmt_stack[-1].append(value_542)
                            value_543 = _Cell(value_542)
                            _stmt_stack[-1].append(value_543)
                            value_544 = local_t2p_l2005_5e6587bdf0_6.get()
                            _stmt_stack[-1].append(value_544)
                            value_545 = _Cell(value_544)
                            _stmt_stack[-1].append(value_545)
                            value_546 = local_t2p_l2006_4eeafad773_7.get()
                            _stmt_stack[-1].append(value_546)
                            value_547 = _Cell(value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = local_t2p_l2007_8fcd3faea7_8.get()
                            _stmt_stack[-1].append(value_548)
                            value_549 = _Cell(value_548)
                            _stmt_stack[-1].append(value_549)
                            value_550 = local_t2p_l2008_5f870fe065_12
                            value_551 = _Cell(value_550)
                            _stmt_stack[-1].append(value_551)
                            value_552 = local_t2p_l2009_f670b30780_16
                            value_553 = _Cell(value_552)
                            _stmt_stack[-1].append(value_553)
                            value_554 = local_t2p_l2011_a12269e2a2_24
                            value_555 = _Cell(value_554)
                            _stmt_stack[-1].append(value_555)
                            def value_556(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7, argument8, argument9, argument10):
                                    return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c3979d6d13(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                def clone():
                                    value_557 = capture0.get()
                                    value_558 = _storage._copy_e18b50ad06c684(value_557, True)
                                    value_559 = _Cell(value_558)
                                    value_560 = capture1.get()
                                    value_561 = _storage._copy_e18b50ad06c684(value_560, True)
                                    value_562 = _Cell(value_561)
                                    value_563 = capture2.get()
                                    value_564 = _storage._copy_e18b50ad06c684(value_563, True)
                                    value_565 = _Cell(value_564)
                                    value_566 = capture3.get()
                                    value_567 = _storage._copy_e18b50ad06c684(value_566, True)
                                    value_568 = _Cell(value_567)
                                    value_569 = capture4.get()
                                    value_570 = _Cell(value_569)
                                    value_571 = capture5.get()
                                    value_572 = _Cell(value_571)
                                    value_573 = capture6.get()
                                    value_574 = _Cell(value_573)
                                    return value_556(value_559, value_562, value_565, value_568, value_570, value_572, value_574)
                                return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c3979d6d13, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_c3979d6d13), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_575 = _roots.keep(value_556(value_543, value_545, value_547, value_549, value_551, value_553, value_555))
                            value_576 = _Cell(value_575)
                            _stmt_stack[-1].append(value_576)
                            value_577 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_537, value_538, value_539, value_540, value_541, value_576)
                            _stmt_stack[-1].append(value_577)
                            value_578 = _Cell(value_577)
                            _stmt_stack[-1].append(value_578)
                            value_579 = _roots.keep(_Vector([value_578], 1))
                            local_t2p_l2043_6d6c4dfcc7_579 = _roots.bind(_Cell(value_579))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_581 = _roots.keep(local_t2p_l2043_6d6c4dfcc7_579)
                        value_582 = value_581
                    value_583 = _Cell(value_582)
                    _stmt_stack[-1].append(value_583)
                    value_584 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_532, value_534, value_536, value_583)
                    _stmt_stack[-1].append(value_584)
                    value_585 = value_584
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_586 = local_t2p_l2002_46b133a14b_3.get()
                        local_t2p_l2044_452e0118f2_586 = value_586
                        _roots.scopes[-1].append(local_t2p_l2044_452e0118f2_586)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_588 = local_t2p_l2044_452e0118f2_586
                        value_589 = _Cell(value_588)
                        _stmt_stack[-1].append(value_589)
                        value_590 = "write"
                        value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
                        _stmt_stack[-1].append(value_591)
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_589, value_592)
                        _stmt_stack[-1].append(value_593)
                        local_t2p_l2045_ad1b40c91f_593 = value_593
                        _roots.scopes[-1].append(local_t2p_l2045_ad1b40c91f_593)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_595 = local_t2p_l2044_452e0118f2_586
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        value_597 = local_t2p_l2045_ad1b40c91f_593
                        value_598 = _Cell(value_597)
                        _stmt_stack[-1].append(value_598)
                        value_599 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_596, value_598)
                        _stmt_stack[-1].append(value_599)
                        local_t2p_l2046_ee3d8f2565_599 = value_599
                        _roots.scopes[-1].append(local_t2p_l2046_ee3d8f2565_599)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_601 = local_t2p_l2046_ee3d8f2565_599
                    value_602 = _Cell(value_601)
                    _stmt_stack[-1].append(value_602)
                    value_603 = local_t2p_l2044_452e0118f2_586
                    value_604 = _Cell(value_603)
                    _stmt_stack[-1].append(value_604)
                    value_605 = local_t2p_l2045_ad1b40c91f_593
                    value_606 = _Cell(value_605)
                    _stmt_stack[-1].append(value_606)
                    with _roots.heap.scope_context:
                        try:
                            value_607 = "}"
                            value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_607,))
                            value_609 = _Cell(value_608)
                            value_610 = _Vector([value_609], 1)
                            local_t2p_l2047_e24c85f04c_610 = _roots.bind(_Cell(value_610))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_612 = _roots.keep(local_t2p_l2047_e24c85f04c_610)
                        value_613 = value_612
                    value_614 = _Cell(value_613)
                    _stmt_stack[-1].append(value_614)
                    value_615 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_602, value_604, value_606, value_614)
                    _stmt_stack[-1].append(value_615)
                    value_616 = value_615
            except (_Return, _Thrown) as _stmt_error:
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
                value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_617)
                return value_617
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f(state, local_t2p_l2157_93a8b1c3f5_0, local_t2p_l2158_8e8c6bef3e_1, local_t2p_l2159_dafe2c5c42_2, local_t2p_l2160_492c193f66_3, local_t2p_l2161_f4c16a19cc_4, local_t2p_l2162_9f7c4d84a0_5, local_t2p_l2163_6d3055cabd_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d96ffbd7f = True
    with state._heap.frame(state, (local_t2p_l2157_93a8b1c3f5_0, local_t2p_l2158_8e8c6bef3e_1, local_t2p_l2159_dafe2c5c42_2, local_t2p_l2160_492c193f66_3, local_t2p_l2161_f4c16a19cc_4, local_t2p_l2162_9f7c4d84a0_5, local_t2p_l2163_6d3055cabd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2164_d42d538b08_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2164_d42d538b08_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("getterConst")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2165_2db45e4e8b_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2165_2db45e4e8b_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("cacheConst")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2166_d0676de4a1_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2166_d0676de4a1_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("outputVar")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2167_87c3888e67_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l2164_d42d538b08_10
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2162_9f7c4d84a0_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("_zod")
                _stmt_stack[-1].append(value_28)
                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("def")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l2165_2db45e4e8b_14
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("addUserConstant")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(2.0)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(True)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                def value_43():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_43()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
                value_44 = _roots.keep(value_43())
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_37, value_38, value_39, value_40, value_41, value_42, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l2161_f4c16a19cc_4.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l2164_d42d538b08_10
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell("getter")
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _roots.keep(_Vector([value_51, value_58], 2))
                        local_t2p_l2168_ed4a0afd03_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = _roots.keep(local_t2p_l2168_ed4a0afd03_59)
                    value_62 = value_61
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("addUserConstant")
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(True)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_47, value_49, value_63, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l2166_d0676de4a1_18
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("addConstant")
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(2.0)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(True)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                def value_77():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_77()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_78 = _roots.keep(value_77())
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_71, value_72, value_73, value_74, value_75, value_76, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2161_f4c16a19cc_4.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_86)
                                local_t2p_l2169_c902aa9eac_86 = value_86
                                _roots.scopes[-1].append(local_t2p_l2169_c902aa9eac_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l2169_c902aa9eac_86
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell("parser")
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_89, value_90, value_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_94 = local_t2p_l2169_c902aa9eac_86
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _roots.keep(_Vector([value_85, value_96], 2))
                        local_t2p_l2170_7df8a7419c_97 = _roots.bind(_Cell(value_97))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = _roots.keep(local_t2p_l2170_7df8a7419c_97)
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("addConstant")
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_81, value_83, value_101, value_102, value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_107 = local_t2p_l2160_492c193f66_3.get()
                        local_t2p_l2171_ce8cce2c40_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l2171_ce8cce2c40_107)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_109 = local_t2p_l2171_ce8cce2c40_107
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = "write"
                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_110, value_113)
                        _stmt_stack[-1].append(value_114)
                        local_t2p_l2172_eb77ed1e84_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_114)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_116 = local_t2p_l2171_ce8cce2c40_107
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l2172_eb77ed1e84_114
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_117, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l2173_c718be7f16_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = local_t2p_l2173_c718be7f16_120
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l2171_ce8cce2c40_107
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    value_126 = local_t2p_l2172_eb77ed1e84_114
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_128 = "if (!"
                            value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = local_t2p_l2166_d0676de4a1_18
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = ".parser) {"
                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_136, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_130, value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _roots.keep(_Vector([value_143], 1))
                            local_t2p_l2174_e12d54565e_144 = _roots.bind(_Cell(value_144))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_146 = _roots.keep(local_t2p_l2174_e12d54565e_144)
                        value_147 = value_146
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_123, value_125, value_127, value_148)
                    _stmt_stack[-1].append(value_149)
                    value_150 = value_149
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_151 = local_t2p_l2160_492c193f66_3.get()
                        local_t2p_l2175_b072bcca05_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l2175_b072bcca05_151)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_153 = local_t2p_l2175_b072bcca05_151
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = "indented"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_154, value_157)
                        _stmt_stack[-1].append(value_158)
                        local_t2p_l2176_62e1e9d264_158 = value_158
                        _roots.scopes[-1].append(local_t2p_l2176_62e1e9d264_158)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_160 = local_t2p_l2175_b072bcca05_151
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = local_t2p_l2176_62e1e9d264_158
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_161, value_163)
                        _stmt_stack[-1].append(value_164)
                        local_t2p_l2177_1529e6bfb8_164 = value_164
                        _roots.scopes[-1].append(local_t2p_l2177_1529e6bfb8_164)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_166 = local_t2p_l2177_1529e6bfb8_164
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l2175_b072bcca05_151
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    value_170 = local_t2p_l2176_62e1e9d264_158
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_172 = _Cell("")
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(1.0)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell("(d) => {\n        d.write(`const inner = ${getterConst}();`);\n        d.write(`${cacheConst}.parser = function(input) {`);\n        d.indented((d2) => {\n            // Use runtime Zod parsing - this correctly handles recursive schemas Pass an empty ctx like runtimeRun does — runtime parsers read ctx.skipChecks/ctx.direction unconditionally and crash on undefined.\n            d2.write(`const result = inner._zod.run({ value: input, issues: [] }, {});`);\n            d2.write(`return result.issues.length === 0 ? result.value : INVALID;`);\n        });\n        d.write(`};`);\n    }")
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(False)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(True)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l2165_2db45e4e8b_14
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l2166_d0676de4a1_18
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            def value_181(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_8463f4f2cd(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_182 = capture0.get()
                                    value_183 = _Cell(value_182)
                                    value_184 = capture1.get()
                                    value_185 = _Cell(value_184)
                                    return value_181(value_183, value_185)
                                return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_8463f4f2cd, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_8463f4f2cd), (state, capture0, capture1,))
                            value_186 = _roots.keep(value_181(value_178, value_180))
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_172, value_173, value_174, value_175, value_176, value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _roots.keep(_Vector([value_189], 1))
                            local_t2p_l2178_38b58ab1e0_190 = _roots.bind(_Cell(value_190))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_192 = _roots.keep(local_t2p_l2178_38b58ab1e0_190)
                        value_193 = value_192
                    value_194 = _Cell(value_193)
                    _stmt_stack[-1].append(value_194)
                    value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_167, value_169, value_171, value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = value_195
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_197 = local_t2p_l2160_492c193f66_3.get()
                        local_t2p_l2179_f924bfa8a1_197 = value_197
                        _roots.scopes[-1].append(local_t2p_l2179_f924bfa8a1_197)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_199 = local_t2p_l2179_f924bfa8a1_197
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = "write"
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_200, value_203)
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l2180_de97ee5f90_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l2180_de97ee5f90_204)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_206 = local_t2p_l2179_f924bfa8a1_197
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = local_t2p_l2180_de97ee5f90_204
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_207, value_209)
                        _stmt_stack[-1].append(value_210)
                        local_t2p_l2181_74553be107_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l2181_74553be107_210)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = local_t2p_l2181_74553be107_210
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = local_t2p_l2179_f924bfa8a1_197
                    value_215 = _Cell(value_214)
                    _stmt_stack[-1].append(value_215)
                    value_216 = local_t2p_l2180_de97ee5f90_204
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    with _roots.heap.scope_context:
                        try:
                            value_218 = "}"
                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
                            value_220 = _Cell(value_219)
                            value_221 = _Vector([value_220], 1)
                            local_t2p_l2182_0f3b409b9e_221 = _roots.bind(_Cell(value_221))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = _roots.keep(local_t2p_l2182_0f3b409b9e_221)
                        value_224 = value_223
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_213, value_215, value_217, value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = value_226
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_228 = local_t2p_l2167_87c3888e67_22
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell("newVar")
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell(1.0)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(True)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(True)
                _stmt_stack[-1].append(value_235)
                def value_236():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_236()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_237 = _roots.keep(value_236())
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_230, value_231, value_232, value_233, value_234, value_235, value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                with _roots.heap.scope_context:
                    try:
                        value_243 = local_t2p_l2161_f4c16a19cc_4.get()
                        value_244 = _Cell(value_243)
                        value_245 = _Vector([value_244], 1)
                        local_t2p_l2183_8bc93859a1_245 = _roots.bind(_Cell(value_245))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_247 = _roots.keep(local_t2p_l2183_8bc93859a1_245)
                    value_248 = value_247
                value_249 = _Cell(value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell("newVar")
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(True)
                _stmt_stack[-1].append(value_251)
                value_252 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_240, value_242, value_249, value_250, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_253)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_255 = local_t2p_l2160_492c193f66_3.get()
                        local_t2p_l2184_9f42a4bd69_255 = value_255
                        _roots.scopes[-1].append(local_t2p_l2184_9f42a4bd69_255)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_257 = local_t2p_l2184_9f42a4bd69_255
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = "write"
                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_258, value_261)
                        _stmt_stack[-1].append(value_262)
                        local_t2p_l2185_58c475bb7c_262 = value_262
                        _roots.scopes[-1].append(local_t2p_l2185_58c475bb7c_262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_264 = local_t2p_l2184_9f42a4bd69_255
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l2185_58c475bb7c_262
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_265, value_267)
                        _stmt_stack[-1].append(value_268)
                        local_t2p_l2186_5ac137252b_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l2186_5ac137252b_268)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_270 = local_t2p_l2186_5ac137252b_268
                    value_271 = _Cell(value_270)
                    _stmt_stack[-1].append(value_271)
                    value_272 = local_t2p_l2184_9f42a4bd69_255
                    value_273 = _Cell(value_272)
                    _stmt_stack[-1].append(value_273)
                    value_274 = local_t2p_l2185_58c475bb7c_262
                    value_275 = _Cell(value_274)
                    _stmt_stack[-1].append(value_275)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_276 = "const "
                            value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                            _stmt_stack[-1].append(value_277)
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = local_t2p_l2167_87c3888e67_22
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_280)
                            _stmt_stack[-1].append(value_281)
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = " = "
                            value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                            _stmt_stack[-1].append(value_286)
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_284, value_287)
                            _stmt_stack[-1].append(value_288)
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_278, value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = _Cell(value_290)
                            _stmt_stack[-1].append(value_291)
                            value_292 = local_t2p_l2166_d0676de4a1_18
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = ".parser("
                            value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                            _stmt_stack[-1].append(value_299)
                            value_300 = _Cell(value_299)
                            _stmt_stack[-1].append(value_300)
                            value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_297, value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = local_t2p_l2163_6d3055cabd_6.get()
                            _stmt_stack[-1].append(value_303)
                            value_304 = _Cell(value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = ");"
                            value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_306, value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_302, value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_291, value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = _roots.keep(_Vector([value_315], 1))
                            local_t2p_l2187_98a3ab2c70_316 = _roots.bind(_Cell(value_316))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_318 = _roots.keep(local_t2p_l2187_98a3ab2c70_316)
                        value_319 = value_318
                    value_320 = _Cell(value_319)
                    _stmt_stack[-1].append(value_320)
                    value_321 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_271, value_273, value_275, value_320)
                    _stmt_stack[-1].append(value_321)
                    value_322 = value_321
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_323 = local_t2p_l2160_492c193f66_3.get()
                        local_t2p_l2188_503b36c4b5_323 = value_323
                        _roots.scopes[-1].append(local_t2p_l2188_503b36c4b5_323)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_325 = local_t2p_l2188_503b36c4b5_323
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = "write"
                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                        _stmt_stack[-1].append(value_328)
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_326, value_329)
                        _stmt_stack[-1].append(value_330)
                        local_t2p_l2189_c95ce782d4_330 = value_330
                        _roots.scopes[-1].append(local_t2p_l2189_c95ce782d4_330)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_332 = local_t2p_l2188_503b36c4b5_323
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = local_t2p_l2189_c95ce782d4_330
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_333, value_335)
                        _stmt_stack[-1].append(value_336)
                        local_t2p_l2190_68946f6079_336 = value_336
                        _roots.scopes[-1].append(local_t2p_l2190_68946f6079_336)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_338 = local_t2p_l2190_68946f6079_336
                    value_339 = _Cell(value_338)
                    _stmt_stack[-1].append(value_339)
                    value_340 = local_t2p_l2188_503b36c4b5_323
                    value_341 = _Cell(value_340)
                    _stmt_stack[-1].append(value_341)
                    value_342 = local_t2p_l2189_c95ce782d4_330
                    value_343 = _Cell(value_342)
                    _stmt_stack[-1].append(value_343)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_344 = "if ("
                            value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = local_t2p_l2167_87c3888e67_22
                            value_348 = _Cell(value_347)
                            _stmt_stack[-1].append(value_348)
                            value_349 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = " === INVALID) return INVALID;"
                            value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                            _stmt_stack[-1].append(value_354)
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_352, value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_346, value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _roots.keep(_Vector([value_359], 1))
                            local_t2p_l2191_fdd3f9dae6_360 = _roots.bind(_Cell(value_360))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_362 = _roots.keep(local_t2p_l2191_fdd3f9dae6_360)
                        value_363 = value_362
                    value_364 = _Cell(value_363)
                    _stmt_stack[-1].append(value_364)
                    value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_339, value_341, value_343, value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = value_365
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_367 = local_t2p_l2167_87c3888e67_22
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_368)
                _stmt_stack[-1].append(value_369)
                _roots.operands[0].append(value_369)
                return value_369
            except (_Return, _Thrown) as _stmt_error:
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
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_370)
                return value_370
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d = False
def fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d(state, local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5, local_t2p_l2278_1ac2de322d_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d, unit_00ad6fb9aff2, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_444b26dc5b65, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_782666ee8d = True
    with state._heap.frame(state, (local_t2p_l2272_3a3034b26b_0, local_t2p_l2273_27c24d3fb4_1, local_t2p_l2274_fd9289a24d_2, local_t2p_l2275_b868aa19b7_3, local_t2p_l2276_d5d6ecaea4_4, local_t2p_l2277_ea4ee45495_5, local_t2p_l2278_1ac2de322d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2279_cf686790b4_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2279_cf686790b4_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("outputVar")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2280_3e4f9a1b51_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2280_3e4f9a1b51_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("innerConst")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2281_1e151c0f9a_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2281_1e151c0f9a_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("catchConst")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l2282_669bd9c4bd_22 = value_22
                _roots.scopes[-1].append(local_t2p_l2282_669bd9c4bd_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("catchHelperConst")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l2283_2dbf54724d_26 = value_26
                _roots.scopes[-1].append(local_t2p_l2283_2dbf54724d_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l2279_cf686790b4_10
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2277_ea4ee45495_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("_zod")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("def")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l2279_cf686790b4_10
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("catchValue")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("CONSTANT_CATCH")
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_45, value_52)
                _stmt_stack[-1].append(value_53)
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
                        value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = "catch with a callback (only a constant catch value compiles)"
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                value_68 = _Cell(value_67)
                                value_69 = False
                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                                value_71 = _Cell(value_70)
                                value_72 = _Vector([value_68, value_71], 2)
                                local_t2p_l2284_7efd6eda57_72 = _roots.bind(_Cell(value_72))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_74 = _roots.keep(local_t2p_l2284_7efd6eda57_72)
                            value_75 = value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_65, value_76)
                        _stmt_stack[-1].append(value_77)
                        raise _Thrown("_exception_e18b50ad06c684", value_77, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_78 = local_t2p_l2280_3e4f9a1b51_14
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("newVar")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(1.0)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_86()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_80, value_81, value_82, value_83, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                with _roots.heap.scope_context:
                    try:
                        value_93 = local_t2p_l2276_d5d6ecaea4_4.get()
                        value_94 = _Cell(value_93)
                        value_95 = _Vector([value_94], 1)
                        local_t2p_l2285_cb2d10ff71_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l2285_cb2d10ff71_95)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell("newVar")
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(True)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_90, value_92, value_99, value_100, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_79, value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_105 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2286_8007a5bccd_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l2286_8007a5bccd_105)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_107 = local_t2p_l2286_8007a5bccd_105
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = "write"
                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_108, value_111)
                        _stmt_stack[-1].append(value_112)
                        local_t2p_l2287_275f1999bb_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l2287_275f1999bb_112)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l2286_8007a5bccd_105
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l2287_275f1999bb_112
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_115, value_117)
                        _stmt_stack[-1].append(value_118)
                        local_t2p_l2288_a507475d5f_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l2288_a507475d5f_118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = local_t2p_l2288_a507475d5f_118
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = local_t2p_l2286_8007a5bccd_105
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    value_124 = local_t2p_l2287_275f1999bb_112
                    value_125 = _Cell(value_124)
                    _stmt_stack[-1].append(value_125)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_126 = "let "
                            value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = local_t2p_l2280_3e4f9a1b51_14
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = " = (() => {"
                            value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_134, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_128, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _roots.keep(_Vector([value_141], 1))
                            local_t2p_l2289_1cf227b0d9_142 = _roots.bind(_Cell(value_142))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_144 = _roots.keep(local_t2p_l2289_1cf227b0d9_142)
                        value_145 = value_144
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_121, value_123, value_125, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = value_147
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_149 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2290_6d1b98ad54_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l2290_6d1b98ad54_149)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l2290_6d1b98ad54_149
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = "indented"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_152, value_155)
                        _stmt_stack[-1].append(value_156)
                        local_t2p_l2291_f043f8c07b_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_156)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l2290_6d1b98ad54_149
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l2291_f043f8c07b_156
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_159, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l2292_b2ab7afeb7_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l2292_b2ab7afeb7_162)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = local_t2p_l2292_b2ab7afeb7_162
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l2290_6d1b98ad54_149
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l2291_f043f8c07b_156
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_170 = _Cell("")
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(1.0)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell("(d) => {\n        const innerOut = compileChild(d, ctx, def.innerType, accessor);\n        d.write(`return ${innerOut};`);\n    }")
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(False)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(True)
                            _stmt_stack[-1].append(value_174)
                            value_175 = local_t2p_l2276_d5d6ecaea4_4.get()
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = local_t2p_l2278_1ac2de322d_6.get()
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l2279_cf686790b4_10
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            def value_181(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_182 = capture0.get()
                                    value_183 = _storage._copy_e18b50ad06c684(value_182, True)
                                    value_184 = _Cell(value_183)
                                    value_185 = capture1.get()
                                    value_186 = _storage._copy_e18b50ad06c684(value_185, True)
                                    value_187 = _Cell(value_186)
                                    value_188 = capture2.get()
                                    value_189 = _Cell(value_188)
                                    return value_181(value_184, value_187, value_189)
                                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_ad3e551d13), (state, capture0, capture1, capture2,))
                            value_190 = _roots.keep(value_181(value_176, value_178, value_180))
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_170, value_171, value_172, value_173, value_174, value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _roots.keep(_Vector([value_193], 1))
                            local_t2p_l2293_7ff8aea2ec_194 = _roots.bind(_Cell(value_194))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_196 = _roots.keep(local_t2p_l2293_7ff8aea2ec_194)
                        value_197 = value_196
                    value_198 = _Cell(value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_165, value_167, value_169, value_198)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_201 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2294_fa6268923a_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l2294_fa6268923a_201)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l2294_fa6268923a_201
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = "write"
                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_204, value_207)
                        _stmt_stack[-1].append(value_208)
                        local_t2p_l2295_2ec9f2604d_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l2295_2ec9f2604d_208)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_210 = local_t2p_l2294_fa6268923a_201
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = local_t2p_l2295_2ec9f2604d_208
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_211, value_213)
                        _stmt_stack[-1].append(value_214)
                        local_t2p_l2296_d3d0ec5a00_214 = value_214
                        _roots.scopes[-1].append(local_t2p_l2296_d3d0ec5a00_214)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_216 = local_t2p_l2296_d3d0ec5a00_214
                    value_217 = _Cell(value_216)
                    _stmt_stack[-1].append(value_217)
                    value_218 = local_t2p_l2294_fa6268923a_201
                    value_219 = _Cell(value_218)
                    _stmt_stack[-1].append(value_219)
                    value_220 = local_t2p_l2295_2ec9f2604d_208
                    value_221 = _Cell(value_220)
                    _stmt_stack[-1].append(value_221)
                    with _roots.heap.scope_context:
                        try:
                            value_222 = "})();"
                            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                            value_224 = _Cell(value_223)
                            value_225 = _Vector([value_224], 1)
                            local_t2p_l2297_0ef6dc4434_225 = _roots.bind(_Cell(value_225))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_227 = _roots.keep(local_t2p_l2297_0ef6dc4434_225)
                        value_228 = value_227
                    value_229 = _Cell(value_228)
                    _stmt_stack[-1].append(value_229)
                    value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_217, value_219, value_221, value_229)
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
                value_232 = local_t2p_l2281_1e151c0f9a_18
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("addConstant")
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(2.0)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell(True)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(True)
                _stmt_stack[-1].append(value_239)
                def value_240():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_240()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_241 = _roots.keep(value_240())
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_234, value_235, value_236, value_237, value_238, value_239, value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l2276_d5d6ecaea4_4.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = local_t2p_l2279_cf686790b4_10
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell("innerType")
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_252, value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _roots.keep(_Vector([value_248, value_255], 2))
                        local_t2p_l2298_63e6832a76_256 = _roots.bind(_Cell(value_256))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_258 = _roots.keep(local_t2p_l2298_63e6832a76_256)
                    value_259 = value_258
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("addConstant")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(True)
                _stmt_stack[-1].append(value_262)
                value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_244, value_246, value_260, value_261, value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_233, value_264)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_266 = local_t2p_l2282_669bd9c4bd_22
                value_267 = _Cell(value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755")
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell("addUserConstant")
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell(2.0)
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}")
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(True)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(True)
                _stmt_stack[-1].append(value_273)
                def value_274():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_274()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
                value_275 = _roots.keep(value_274())
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_268, value_269, value_270, value_271, value_272, value_273, value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l2276_d5d6ecaea4_4.get()
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = local_t2p_l2279_cf686790b4_10
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = _Cell("catchValue")
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _roots.keep(_Vector([value_282, value_289], 2))
                        local_t2p_l2299_4284c996c6_290 = _roots.bind(_Cell(value_290))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_292 = _roots.keep(local_t2p_l2299_4284c996c6_290)
                    value_293 = value_292
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell("addUserConstant")
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(True)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_294, value_295, value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_267, value_298)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_300 = local_t2p_l2283_2dbf54724d_26
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                _stmt_stack[-1].append(value_302)
                value_303 = _Cell("addConstant")
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(2.0)
                _stmt_stack[-1].append(value_304)
                value_305 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                _stmt_stack[-1].append(value_305)
                value_306 = _Cell(True)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell(True)
                _stmt_stack[-1].append(value_307)
                def value_308():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_308()
                    return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                value_309 = _roots.keep(value_308())
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_302, value_303, value_304, value_305, value_306, value_307, value_310)
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_315 = local_t2p_l2276_d5d6ecaea4_4.get()
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:89041")
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("runtimeCatch")
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(3.0)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("function runtimeCatch(innerSchema, catchValue, value) {\n    const result = innerSchema._zod.run({ value, issues: [] }, {});\n    if (result && typeof result.then === \"function\")\n        return INVALID;\n    const r = result;\n    if (r.issues.length === 0)\n        return r.value;\n    // Only reached for a catch value that ignores the parse context — codegen refuses the rest — so there are no issues to finalize and nothing here needs the caller's error map.\n    return catchValue();\n}")
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(True)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(True)
                        _stmt_stack[-1].append(value_322)
                        def value_323():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_323()
                            return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_e32621ca42), (state, ))
                        value_324 = _roots.keep(value_323())
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_317, value_318, value_319, value_320, value_321, value_322, value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _roots.keep(_Vector([value_316, value_327], 2))
                        local_t2p_l2300_4d77deacbf_328 = _roots.bind(_Cell(value_328))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_330 = _roots.keep(local_t2p_l2300_4d77deacbf_328)
                    value_331 = value_330
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("addConstant")
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(True)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_312, value_314, value_332, value_333, value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_336)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_338 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2301_c96c311476_338 = value_338
                        _roots.scopes[-1].append(local_t2p_l2301_c96c311476_338)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_340 = local_t2p_l2301_c96c311476_338
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = "write"
                        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_341, value_344)
                        _stmt_stack[-1].append(value_345)
                        local_t2p_l2302_1c26a75962_345 = value_345
                        _roots.scopes[-1].append(local_t2p_l2302_1c26a75962_345)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_347 = local_t2p_l2301_c96c311476_338
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = local_t2p_l2302_1c26a75962_345
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_348, value_350)
                        _stmt_stack[-1].append(value_351)
                        local_t2p_l2303_3138060387_351 = value_351
                        _roots.scopes[-1].append(local_t2p_l2303_3138060387_351)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_353 = local_t2p_l2303_3138060387_351
                    value_354 = _Cell(value_353)
                    _stmt_stack[-1].append(value_354)
                    value_355 = local_t2p_l2301_c96c311476_338
                    value_356 = _Cell(value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = local_t2p_l2302_1c26a75962_345
                    value_358 = _Cell(value_357)
                    _stmt_stack[-1].append(value_358)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_359 = "if ("
                            value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = local_t2p_l2280_3e4f9a1b51_14
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_365)
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = " === INVALID) {"
                            value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_367, value_370)
                            _stmt_stack[-1].append(value_371)
                            value_372 = _Cell(value_371)
                            _stmt_stack[-1].append(value_372)
                            value_373 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_361, value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = _roots.keep(_Vector([value_374], 1))
                            local_t2p_l2304_d2981250c3_375 = _roots.bind(_Cell(value_375))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_377 = _roots.keep(local_t2p_l2304_d2981250c3_375)
                        value_378 = value_377
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_354, value_356, value_358, value_379)
                    _stmt_stack[-1].append(value_380)
                    value_381 = value_380
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_382 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2305_2b7feb29ae_382 = value_382
                        _roots.scopes[-1].append(local_t2p_l2305_2b7feb29ae_382)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_384 = local_t2p_l2305_2b7feb29ae_382
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = "indented"
                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_385, value_388)
                        _stmt_stack[-1].append(value_389)
                        local_t2p_l2306_b959f12cc5_389 = value_389
                        _roots.scopes[-1].append(local_t2p_l2306_b959f12cc5_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_391 = local_t2p_l2305_2b7feb29ae_382
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = local_t2p_l2306_b959f12cc5_389
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_392, value_394)
                        _stmt_stack[-1].append(value_395)
                        local_t2p_l2307_84702502d9_395 = value_395
                        _roots.scopes[-1].append(local_t2p_l2307_84702502d9_395)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_397 = local_t2p_l2307_84702502d9_395
                    value_398 = _Cell(value_397)
                    _stmt_stack[-1].append(value_398)
                    value_399 = local_t2p_l2305_2b7feb29ae_382
                    value_400 = _Cell(value_399)
                    _stmt_stack[-1].append(value_400)
                    value_401 = local_t2p_l2306_b959f12cc5_389
                    value_402 = _Cell(value_401)
                    _stmt_stack[-1].append(value_402)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_403 = _Cell("")
                            _stmt_stack[-1].append(value_403)
                            value_404 = _Cell(1.0)
                            _stmt_stack[-1].append(value_404)
                            value_405 = _Cell("(d) => {\n        d.write(`${outputVar} = ${catchHelperConst}(${innerConst}, ${catchConst}, ${accessor});`);\n        d.write(`if (${outputVar} === INVALID) return INVALID;`);\n    }")
                            _stmt_stack[-1].append(value_405)
                            value_406 = _Cell(False)
                            _stmt_stack[-1].append(value_406)
                            value_407 = _Cell(True)
                            _stmt_stack[-1].append(value_407)
                            value_408 = local_t2p_l2278_1ac2de322d_6.get()
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = local_t2p_l2280_3e4f9a1b51_14
                            value_411 = _Cell(value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = local_t2p_l2281_1e151c0f9a_18
                            value_413 = _Cell(value_412)
                            _stmt_stack[-1].append(value_413)
                            value_414 = local_t2p_l2282_669bd9c4bd_22
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = local_t2p_l2283_2dbf54724d_26
                            value_417 = _Cell(value_416)
                            _stmt_stack[-1].append(value_417)
                            def value_418(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_04da6d095d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_419 = capture0.get()
                                    value_420 = _storage._copy_e18b50ad06c684(value_419, True)
                                    value_421 = _Cell(value_420)
                                    value_422 = capture1.get()
                                    value_423 = _Cell(value_422)
                                    value_424 = capture2.get()
                                    value_425 = _Cell(value_424)
                                    value_426 = capture3.get()
                                    value_427 = _Cell(value_426)
                                    value_428 = capture4.get()
                                    value_429 = _Cell(value_428)
                                    return value_418(value_421, value_423, value_425, value_427, value_429)
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_04da6d095d, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_04da6d095d), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_430 = _roots.keep(value_418(value_409, value_411, value_413, value_415, value_417))
                            value_431 = _Cell(value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_403, value_404, value_405, value_406, value_407, value_431)
                            _stmt_stack[-1].append(value_432)
                            value_433 = _Cell(value_432)
                            _stmt_stack[-1].append(value_433)
                            value_434 = _roots.keep(_Vector([value_433], 1))
                            local_t2p_l2308_5d6e7580c6_434 = _roots.bind(_Cell(value_434))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_436 = _roots.keep(local_t2p_l2308_5d6e7580c6_434)
                        value_437 = value_436
                    value_438 = _Cell(value_437)
                    _stmt_stack[-1].append(value_438)
                    value_439 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_398, value_400, value_402, value_438)
                    _stmt_stack[-1].append(value_439)
                    value_440 = value_439
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_441 = local_t2p_l2275_b868aa19b7_3.get()
                        local_t2p_l2309_38f76ef0db_441 = value_441
                        _roots.scopes[-1].append(local_t2p_l2309_38f76ef0db_441)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_443 = local_t2p_l2309_38f76ef0db_441
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = "write"
                        value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                        _stmt_stack[-1].append(value_446)
                        value_447 = _Cell(value_446)
                        _stmt_stack[-1].append(value_447)
                        value_448 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_444, value_447)
                        _stmt_stack[-1].append(value_448)
                        local_t2p_l2310_c8dde78b63_448 = value_448
                        _roots.scopes[-1].append(local_t2p_l2310_c8dde78b63_448)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_450 = local_t2p_l2309_38f76ef0db_441
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = local_t2p_l2310_c8dde78b63_448
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_451, value_453)
                        _stmt_stack[-1].append(value_454)
                        local_t2p_l2311_e24e86dba7_454 = value_454
                        _roots.scopes[-1].append(local_t2p_l2311_e24e86dba7_454)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_456 = local_t2p_l2311_e24e86dba7_454
                    value_457 = _Cell(value_456)
                    _stmt_stack[-1].append(value_457)
                    value_458 = local_t2p_l2309_38f76ef0db_441
                    value_459 = _Cell(value_458)
                    _stmt_stack[-1].append(value_459)
                    value_460 = local_t2p_l2310_c8dde78b63_448
                    value_461 = _Cell(value_460)
                    _stmt_stack[-1].append(value_461)
                    with _roots.heap.scope_context:
                        try:
                            value_462 = "}"
                            value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                            value_464 = _Cell(value_463)
                            value_465 = _Vector([value_464], 1)
                            local_t2p_l2312_39f143f72d_465 = _roots.bind(_Cell(value_465))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_467 = _roots.keep(local_t2p_l2312_39f143f72d_465)
                        value_468 = value_467
                    value_469 = _Cell(value_468)
                    _stmt_stack[-1].append(value_469)
                    value_470 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_457, value_459, value_461, value_469)
                    _stmt_stack[-1].append(value_470)
                    value_471 = value_470
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_472 = local_t2p_l2280_3e4f9a1b51_14
                value_473 = _Cell(value_472)
                _stmt_stack[-1].append(value_473)
                value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473)
                _stmt_stack[-1].append(value_474)
                raise _Return(value_474)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_475)
                raise _Return(value_475)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2, unit_54ba92d0e240
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2:
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2a9b0144a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2, unit_0fd696333616
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7e7a388e2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cdcca85024 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67(state, local_t2p_l2470_7d04291b05_0, local_t2p_l2471_eb2834472f_1, local_t2p_l2472_1dd63f55ca_2, local_t2p_l2473_648257109e_3, local_t2p_l2474_9d82f96cae_4, local_t2p_l2475_4c16e8c6e2_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d2cc66d67 = True
    with state._heap.frame(state, (local_t2p_l2470_7d04291b05_0, local_t2p_l2471_eb2834472f_1, local_t2p_l2472_1dd63f55ca_2, local_t2p_l2473_648257109e_3, local_t2p_l2474_9d82f96cae_4, local_t2p_l2475_4c16e8c6e2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2470_7d04291b05_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2471_eb2834472f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2475_4c16e8c6e2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2472_1dd63f55ca_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2473_648257109e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2475_4c16e8c6e2_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2475_4c16e8c6e2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_b006cc83de(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a76566558 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a76566558(state, local_t2p_l2496_cc2474c345_0, local_t2p_l2497_7055b39e26_1, local_t2p_l2498_a9388efdb3_2, local_t2p_l2499_5ceae92f47_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a76566558"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a76566558, unit_67ea2f6cc884, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a76566558:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a76566558 = True
    with state._heap.frame(state, (local_t2p_l2496_cc2474c345_0, local_t2p_l2497_7055b39e26_1, local_t2p_l2498_a9388efdb3_2, local_t2p_l2499_5ceae92f47_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2497_7055b39e26_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2496_cc2474c345_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2499_5ceae92f47_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_923c05ea28(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912(state, local_t2p_l2568_45b3acf7d9_0, local_t2p_l2569_1d1a1e4247_1, local_t2p_l2570_dcb02b1c23_2, local_t2p_l2571_ed79840e72_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912, unit_c5fed1039dd5, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95f8f6912 = True
    with state._heap.frame(state, (local_t2p_l2568_45b3acf7d9_0, local_t2p_l2569_1d1a1e4247_1, local_t2p_l2570_dcb02b1c23_2, local_t2p_l2571_ed79840e72_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2570_dcb02b1c23_2.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2569_1d1a1e4247_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2571_ed79840e72_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2568_45b3acf7d9_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2571_ed79840e72_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_6d7d63488e(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e(state, local_t2p_l2612_d68874409b_0, local_t2p_l2613_c60f8bb757_1, local_t2p_l2614_64b6db43fa_2, local_t2p_l2615_2f658c6c21_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e, unit_b0a1f694f5e0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e = True
    with state._heap.frame(state, (local_t2p_l2612_d68874409b_0, local_t2p_l2613_c60f8bb757_1, local_t2p_l2614_64b6db43fa_2, local_t2p_l2615_2f658c6c21_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2613_c60f8bb757_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2615_2f658c6c21_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2612_d68874409b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2615_2f658c6c21_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2615_2f658c6c21_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_c08968959d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2580b90038 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2580b90038(state, local_t2p_l2624_5b39513ebe_0, local_t2p_l2625_0ac5c67c67_1, local_t2p_l2626_7b4300c799_2, local_t2p_l2627_8f038299e1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2580b90038"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2580b90038, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2580b90038:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2580b90038 = True
    with state._heap.frame(state, (local_t2p_l2624_5b39513ebe_0, local_t2p_l2625_0ac5c67c67_1, local_t2p_l2626_7b4300c799_2, local_t2p_l2627_8f038299e1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2625_0ac5c67c67_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2627_8f038299e1_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2624_5b39513ebe_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2627_8f038299e1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2627_8f038299e1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2627_8f038299e1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2627_8f038299e1_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_a5ca4fba46(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb(state, local_t2p_l2652_4b7793be90_0, local_t2p_l2653_ba879553c1_1, local_t2p_l2654_20bcddf4ad_2, local_t2p_l2655_b827e3bef0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb = True
    with state._heap.frame(state, (local_t2p_l2652_4b7793be90_0, local_t2p_l2653_ba879553c1_1, local_t2p_l2654_20bcddf4ad_2, local_t2p_l2655_b827e3bef0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2653_ba879553c1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2652_4b7793be90_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2655_b827e3bef0_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn____npm_cache_packages_e149b34141797f1bdf_db42fc9ac9(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3644cba936 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3644cba936(state, local_t2p_l2664_55074d5486_0, local_t2p_l2665_801c35dd20_1, local_t2p_l2666_8a1fe421eb_2, local_t2p_l2667_ed06f3093e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3644cba936"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3644cba936, unit_20d5a04e0279, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3644cba936:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3644cba936 = True
    with state._heap.frame(state, (local_t2p_l2664_55074d5486_0, local_t2p_l2665_801c35dd20_1, local_t2p_l2666_8a1fe421eb_2, local_t2p_l2667_ed06f3093e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2665_801c35dd20_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2664_55074d5486_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2667_ed06f3093e_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_b50df63b0a(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c(state, local_t2p_l2668_88db75a495_0, local_t2p_l2669_51c0d98159_1, local_t2p_l2670_63dc496705_2, local_t2p_l2671_a152dd866f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c = True
    with state._heap.frame(state, (local_t2p_l2668_88db75a495_0, local_t2p_l2669_51c0d98159_1, local_t2p_l2670_63dc496705_2, local_t2p_l2671_a152dd866f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2669_51c0d98159_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2668_88db75a495_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2671_a152dd866f_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_88b78055d6(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
                _stmt_stack[-1].append(value_36)
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a(state, local_t2p_l2684_a256f8fb03_0, local_t2p_l2685_0a225134e0_1, local_t2p_l2686_8b4b91ee4f_2, local_t2p_l2687_833913b5b0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a = True
    with state._heap.frame(state, (local_t2p_l2684_a256f8fb03_0, local_t2p_l2685_0a225134e0_1, local_t2p_l2686_8b4b91ee4f_2, local_t2p_l2687_833913b5b0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2685_0a225134e0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2687_833913b5b0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2684_a256f8fb03_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2687_833913b5b0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2687_833913b5b0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_866825cb10(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266(state, local_t2p_l3064_873c5c774d_0, local_t2p_l3065_4cc9e4b2f3_1, local_t2p_l3066_e09aba16e3_2, local_t2p_l3067_6697fd0620_3, local_t2p_l3068_29f7341b4e_4, local_t2p_l3069_82e2dd8596_5, local_t2p_l3070_3c97677913_6, local_t2p_l3071_13aeff033f_7, local_t2p_l3072_0e774b8190_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266, unit_b0a1f694f5e0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f49c26d266 = True
    with state._heap.frame(state, (local_t2p_l3064_873c5c774d_0, local_t2p_l3065_4cc9e4b2f3_1, local_t2p_l3066_e09aba16e3_2, local_t2p_l3067_6697fd0620_3, local_t2p_l3068_29f7341b4e_4, local_t2p_l3069_82e2dd8596_5, local_t2p_l3070_3c97677913_6, local_t2p_l3071_13aeff033f_7, local_t2p_l3072_0e774b8190_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3064_873c5c774d_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3065_4cc9e4b2f3_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3066_e09aba16e3_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3067_6697fd0620_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3068_29f7341b4e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3072_0e774b8190_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3069_82e2dd8596_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3070_3c97677913_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3072_0e774b8190_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_2b695a7e42(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b9132e65 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodCompileAsyncError")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fed26d3a0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ZodCompileUnsupportedError")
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
