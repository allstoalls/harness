# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b(state, local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b, unit_05c5b9600a1d, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c37edc49b = True
    with state._heap.frame(state, (local_t2p_l18_8601e4b9fd_0, local_t2p_l19_4c1a73dcb3_1, local_t2p_l20_414de710bd_2, local_t2p_l21_5df930dc86_3, local_t2p_l22_ac72df1520_4, local_t2p_l23_70c7383ef8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l24_80c640f929_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("fallbackRun")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l25_e68f9c066f_13 = value_13
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("result")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l26_3953cfda15_17 = value_17
                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l24_80c640f929_9.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l23_70c7383ef8_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_25 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_25)
                            local_t2p_l27_bbe1d21ecf_25 = value_25
                            _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_25)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_27 = local_t2p_l27_bbe1d21ecf_25
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l23_70c7383ef8_5.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_28, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l27_bbe1d21ecf_25
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("async")
                            _stmt_stack[-1].append(value_34)
                            value_35 = False
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_33, value_34, value_37)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l27_bbe1d21ecf_25
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("abortEarly")
                            _stmt_stack[-1].append(value_41)
                            value_42 = True
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_40, value_41, value_44)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = local_t2p_l27_bbe1d21ecf_25
                        value_47 = value_46
                    value_24 = value_47
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_48)
                            local_t2p_l28_fa5f01525c_48 = value_48
                            _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_48)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l28_fa5f01525c_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("async")
                            _stmt_stack[-1].append(value_52)
                            value_53 = False
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_51, value_52, value_55)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_57 = local_t2p_l28_fa5f01525c_48
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("abortEarly")
                            _stmt_stack[-1].append(value_59)
                            value_60 = True
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_58, value_59, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = local_t2p_l28_fa5f01525c_48
                        value_65 = value_64
                    value_24 = value_65
                value_66 = _Cell(value_24)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l25_e68f9c066f_13
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l21_5df930dc86_3.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell("_zod")
                _stmt_stack[-1].append(value_72)
                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("bag")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("fallbackRun")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l26_3953cfda15_17
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_83, value_85)
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = local_t2p_l25_e68f9c066f_13
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_90)
                if value_91:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l24_80c640f929_9.get()
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                                _stmt_stack[-1].append(value_94)
                                local_t2p_l29_4c5d1997b2_94 = value_94
                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_96 = state.global____npm_cache_packages_e149b34141797f1bdf_539094a9a3.get()
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell("COMPILE_FALLBACK")
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_97, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l30_f4b3324412_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_99)
                            except (_Return, _Thrown) as _stmt_error:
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
                                try:
                                    value_101 = True
                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                    local_t2p_l31_c45a39a612_102 = value_102
                                    _roots.scopes[-1].append(local_t2p_l31_c45a39a612_102)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_104 = local_t2p_l29_4c5d1997b2_94
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = local_t2p_l30_f4b3324412_99
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = local_t2p_l31_c45a39a612_102
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(True)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_105, value_107, value_109, value_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_112 = local_t2p_l31_c45a39a612_102
                                value_113 = value_112
                            value_114 = _roots.keep(value_113)
                    except (_Return, _Thrown) as _stmt_error:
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
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_115 = local_t2p_l25_e68f9c066f_13
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_121():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_122 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_122)
                                                        local_t2p_l32_adacdc6612_122 = value_122
                                                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_122)
                                                    with _roots.heap.statement_context:
                                                        value_124 = local_t2p_l32_adacdc6612_122
                                                        value_125 = _Cell(value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell("value")
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = local_t2p_l22_ac72df1520_4.get()
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_128)
                                                    with _roots.heap.statement_context:
                                                        value_130 = local_t2p_l32_adacdc6612_122
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = _Cell("issues")
                                                        _stmt_stack[-1].append(value_132)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_133 = _Vector([], 0)
                                                                local_t2p_l33_2273933e52_133 = _roots.bind(_Cell(value_133))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_135 = _roots.keep(local_t2p_l33_2273933e52_133)
                                                            value_136 = value_135
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_131, value_132, value_139)
                                                    value_141 = local_t2p_l32_adacdc6612_122
                                                    value_142 = value_141
                                                return value_142
                                            value_143 = _roots.keep(value_121())
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = local_t2p_l24_80c640f929_9.get()
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = _Cell(value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = _Cell(value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _roots.keep(_Vector([value_144, value_148], 2))
                                            local_t2p_l34_ff37ecc8ca_149 = _roots.bind(_Cell(value_149))
                                        value_151 = _roots.keep(local_t2p_l34_ff37ecc8ca_149)
                                        value_152 = value_151
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell("fallbackRun")
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(True)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_153, value_154, value_155)
                                    _stmt_stack[-1].append(value_156)
                                    local_t2p_l35_b2aa569bbd_156 = value_156
                                    _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_156)
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l26_3953cfda15_17
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = local_t2p_l35_b2aa569bbd_156
                                    value_161 = _Cell(value_160)
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_159, value_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_163 = local_t2p_l35_b2aa569bbd_156
                                value_164 = value_163
                            value_165 = _roots.keep(value_164)
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_166 = local_t2p_l21_5df930dc86_3.get()
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_168)
                                            value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                                            _stmt_stack[-1].append(value_169)
                                            local_t2p_l36_817f2a98e4_169 = value_169
                                            _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_169)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_171 = local_t2p_l36_817f2a98e4_169
                                            value_172 = _Cell(value_171)
                                            _stmt_stack[-1].append(value_172)
                                            value_173 = "run"
                                            value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_173,))
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = _Cell(value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_172, value_175)
                                            _stmt_stack[-1].append(value_176)
                                            local_t2p_l37_91a9f6584d_176 = value_176
                                            _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_176)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_178 = local_t2p_l36_817f2a98e4_169
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = local_t2p_l37_91a9f6584d_176
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_179, value_181)
                                            _stmt_stack[-1].append(value_182)
                                            local_t2p_l38_1ba6fabe56_182 = value_182
                                            _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_182)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_184 = local_t2p_l38_1ba6fabe56_182
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = local_t2p_l36_817f2a98e4_169
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = local_t2p_l37_91a9f6584d_176
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        def value_190():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_191 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_191)
                                                            local_t2p_l39_f5e4bdac94_191 = value_191
                                                            _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_191)
                                                        with _roots.heap.statement_context:
                                                            value_193 = local_t2p_l39_f5e4bdac94_191
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = _Cell("value")
                                                            _stmt_stack[-1].append(value_195)
                                                            value_196 = local_t2p_l22_ac72df1520_4.get()
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = _Cell(value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_194, value_195, value_197)
                                                        with _roots.heap.statement_context:
                                                            value_199 = local_t2p_l39_f5e4bdac94_191
                                                            value_200 = _Cell(value_199)
                                                            _stmt_stack[-1].append(value_200)
                                                            value_201 = _Cell("issues")
                                                            _stmt_stack[-1].append(value_201)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_202 = _Vector([], 0)
                                                                    local_t2p_l40_8779ef86a9_202 = _roots.bind(_Cell(value_202))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_204 = _roots.keep(local_t2p_l40_8779ef86a9_202)
                                                                value_205 = value_204
                                                            value_206 = _Cell(value_205)
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_206)
                                                            _stmt_stack[-1].append(value_207)
                                                            value_208 = _Cell(value_207)
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_200, value_201, value_208)
                                                        value_210 = local_t2p_l39_f5e4bdac94_191
                                                        value_211 = value_210
                                                    value_212 = _Cell(value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = local_t2p_l24_80c640f929_9.get()
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(value_215)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _roots.keep(_Vector([value_212, value_216], 2))
                                                    local_t2p_l41_2e65edf862_217 = _roots.bind(_Cell(value_217))
                                                value_219 = _roots.keep(local_t2p_l41_2e65edf862_217)
                                                value_220 = value_219
                                            return value_220
                                        value_221 = _roots.keep(value_190())
                                        value_222 = _Cell(value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_185, value_187, value_189, value_222)
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = value_223
                                    local_t2p_l42_cf6373f4d7_224 = value_224
                                    _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_224)
                                _stmt_stack.append([])
                                try:
                                    value_226 = local_t2p_l26_3953cfda15_17
                                    value_227 = _Cell(value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = local_t2p_l42_cf6373f4d7_224
                                    value_229 = _Cell(value_228)
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_227, value_229)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_231 = local_t2p_l42_cf6373f4d7_224
                                value_232 = value_231
                            value_233 = _roots.keep(value_232)
            _stmt_stack.append([])
            try:
                value_234 = local_t2p_l26_3953cfda15_17
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("Promise")
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(True)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_238, value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_237, value_241)
                value_243 = value_242
                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_243,))
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                if value_246:
                    _stmt_stack.append([])
                    try:
                        value_247 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("$ZodAsyncError")
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        with _roots.heap.scope_context:
                            try:
                                value_254 = _Vector([], 0)
                                local_t2p_l43_afdf41e8b9_254 = _roots.bind(_Cell(value_254))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_256 = _roots.keep(local_t2p_l43_afdf41e8b9_254)
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_253, value_258)
                        _stmt_stack[-1].append(value_259)
                        raise _Thrown("_exception_e18b50ad06c684", value_259, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_260 = local_t2p_l26_3953cfda15_17
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("issues")
                _stmt_stack[-1].append(value_264)
                value_265 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_263, value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = _Cell("length")
                _stmt_stack[-1].append(value_267)
                value_268 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_266, value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = 0.0
                value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_270,))
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(value_271)
                _stmt_stack[-1].append(value_272)
                value_273 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_269, value_272)
                value_274 = value_273
                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_274,))
                _stmt_stack[-1].append(value_275)
                raise _Return(value_275)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_276)
                raise _Return(value_276)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3, unit_a1cb8cd74ab7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3 = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l124_90f030d837_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l121_e79894b9e9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l122_6062ad4e09_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l124_90f030d837_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l124_90f030d837_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l124_90f030d837_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l124_90f030d837_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(3.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a038639ede = False
def fn____npm_cache_packages_e149b34141797f1bdf_a038639ede(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a038639ede"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a038639ede, unit_a28d0c353178, unit_ac73ed8aef22, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a038639ede:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a038639ede = True
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("result_1191")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("issues")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("length")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l195_c327a541d6_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l196_c7afb23433_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1):
                    def invoke(argument2):
                        return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        return value_24(value_27, value_29)
                    return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_24f7909a7b), (state, capture0, capture1,))
                value_30 = _roots.keep(value_24(value_21, value_23))
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_31)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_114a808af3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_114a808af3(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3, local_t2p_l335_a902c26e78_4, local_t2p_l336_38fbb941ca_5, local_t2p_l337_e2a8cb9c5b_6, local_t2p_l338_73e917c1d2_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_114a808af3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_114a808af3, unit_2bd129bcdd53, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_114a808af3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_e as unit_2bd129bcdd53
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_114a808af3 = True
    with state._heap.frame(state, (local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3, local_t2p_l335_a902c26e78_4, local_t2p_l336_38fbb941ca_5, local_t2p_l337_e2a8cb9c5b_6, local_t2p_l338_73e917c1d2_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_19 = local_t2p_l331_04a0b96ad3_0.get()
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = _Cell(value_19)
                                    _stmt_stack[-1].append(value_20)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_21():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_22 = local_t2p_l332_2e8e5cea2c_1.get()
                                                        if value_22 is None:
                                                            raise PortableFault(1, None)
                                                        value_23 = value_22.get()
                                                        local_t2p_l339_697156627f_23 = value_23
                                                        _roots.scopes[-1].append(local_t2p_l339_697156627f_23)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_25 = local_t2p_l339_697156627f_23
                                                        value_26 = _Cell(value_25)
                                                        _stmt_stack[-1].append(value_26)
                                                        value_27 = "map"
                                                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = _Cell(value_28)
                                                        _stmt_stack[-1].append(value_29)
                                                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                                        _stmt_stack[-1].append(value_30)
                                                        local_t2p_l340_8671252379_30 = value_30
                                                        _roots.scopes[-1].append(local_t2p_l340_8671252379_30)
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l339_697156627f_23
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = local_t2p_l340_8671252379_30
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        local_t2p_l341_e05c5baa67_36 = value_36
                                                        _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_36)
                                                    value_38 = local_t2p_l341_e05c5baa67_36
                                                    value_39 = _Cell(value_38)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = local_t2p_l339_697156627f_23
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = local_t2p_l340_8671252379_30
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_44 = _Cell("")
                                                            _stmt_stack[-1].append(value_44)
                                                            value_45 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_45)
                                                            value_46 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                                                            _stmt_stack[-1].append(value_46)
                                                            value_47 = _Cell(False)
                                                            _stmt_stack[-1].append(value_47)
                                                            value_48 = _Cell(True)
                                                            _stmt_stack[-1].append(value_48)
                                                            value_49 = local_t2p_l333_c4a0bbdee7_2.get()
                                                            _stmt_stack[-1].append(value_49)
                                                            value_50 = _Cell(value_49)
                                                            _stmt_stack[-1].append(value_50)
                                                            def value_51(capture0):
                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                    return unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                def clone():
                                                                    value_52 = capture0.get()
                                                                    value_53 = _Cell(value_52)
                                                                    return value_51(value_53)
                                                                return _Function(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e, invoke, clone, state._function_code(unit_2bd129bcdd53.fn____npm_cache_packages_e149b34141797f1bdf_90e7076f7e), (state, capture0,))
                                                            value_54 = _roots.keep(value_51(value_50))
                                                            value_55 = _Cell(value_54)
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_44, value_45, value_46, value_47, value_48, value_55)
                                                            _stmt_stack[-1].append(value_56)
                                                            value_57 = _Cell(value_56)
                                                            _stmt_stack[-1].append(value_57)
                                                            value_58 = _roots.keep(_Vector([value_57], 1))
                                                            local_t2p_l342_b343c6b969_58 = _roots.bind(_Cell(value_58))
                                                        value_60 = _roots.keep(local_t2p_l342_b343c6b969_58)
                                                        value_61 = value_60
                                                    value_62 = _Cell(value_61)
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = value_63
                                                return value_64
                                            value_65 = _roots.keep(value_21())
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _roots.keep(_Vector([value_66], 1))
                                            local_t2p_l343_a5205c3b57_67 = _roots.bind(_Cell(value_67))
                                        value_69 = _roots.keep(local_t2p_l343_a5205c3b57_67)
                                        value_70 = value_69
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_20, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    local_t2p_l344_14dfc5db96_72 = value_72
                                    _roots.scopes[-1].append(local_t2p_l344_14dfc5db96_72)
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l334_b526001ead_3.get()
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l344_14dfc5db96_72
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_79 = local_t2p_l344_14dfc5db96_72
                                value_80 = value_79
                            value_81 = _roots.keep(value_80)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_82 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(True)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l345_3f7dd99a61_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_84)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_86 = local_t2p_l332_2e8e5cea2c_1.get()
                                    value_87 = local_t2p_l345_3f7dd99a61_84
                                    if value_86 is None:
                                        raise PortableFault(1, None)
                                    value_86.value = value_87
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l345_3f7dd99a61_84
                                value_89 = value_88
                            value_90 = _roots.keep(value_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_91 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l346_6915abd1f2_93 = value_93
                                    _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_93)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_95 = local_t2p_l333_c4a0bbdee7_2.get()
                                    value_96 = local_t2p_l346_6915abd1f2_93
                                    if value_95 is None:
                                        raise PortableFault(1, None)
                                    value_95.value = value_96
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = local_t2p_l346_6915abd1f2_93
                                value_98 = value_97
                            value_99 = _roots.keep(value_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l334_b526001ead_3.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                _stmt_stack[-1].append(value_102)
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74781b5bf1 = True
    with state._heap.frame(state, (local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l415_301f0c8f2d_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("value_3344")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l415_301f0c8f2d_1.get()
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
                value_11 = local_t2p_l415_301f0c8f2d_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l414_2e85eb511f_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_3d31dae81a), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f = False
def fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f(state, local_t2p_l461_2459c399db_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f, unit_02428befb117, unit_51fda80c043a, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f = True
    with state._heap.frame(state, (local_t2p_l461_2459c399db_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("result_5711")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Promise")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_8, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0):
                        return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1(state, _Cell(argument0))
                    def clone():
                        return value_20()
                    return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b4ae2808e1), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d822008773 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d822008773(state, local_t2p_l462_8dbc4a143e_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d822008773"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d822008773, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d822008773:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d822008773 = True
    with state._heap.frame(state, (local_t2p_l462_8dbc4a143e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l462_8dbc4a143e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("result_5711")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l462_8dbc4a143e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l462_8dbc4a143e_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_25b592ce8f), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32(state, local_t2p_l610_8fcb7e5587_0, local_t2p_l611_023b6f0a0f_1, local_t2p_l612_762577214f_2, local_t2p_l613_d8b1291d46_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32, unit_c5fed1039dd5, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cd92d7f32 = True
    with state._heap.frame(state, (local_t2p_l610_8fcb7e5587_0, local_t2p_l611_023b6f0a0f_1, local_t2p_l612_762577214f_2, local_t2p_l613_d8b1291d46_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l613_d8b1291d46_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l610_8fcb7e5587_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l611_023b6f0a0f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l613_d8b1291d46_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_8e2565e66c(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3(state, local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1, local_t2p_l645_e74e9d1d11_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3, unit_5c9e608c7107, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_67c74f4ad3 = True
    with state._heap.frame(state, (local_t2p_l643_9b82357b6d_0, local_t2p_l644_1fb6468999_1, local_t2p_l645_e74e9d1d11_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l645_e74e9d1d11_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("value_7058")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l645_e74e9d1d11_2.get()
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
                value_12 = local_t2p_l645_e74e9d1d11_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l643_9b82357b6d_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l644_1fb6468999_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_bacde09177(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_bacde09177, invoke, clone, state._function_code(unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_bacde09177), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb = False
def fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb(state, local_t2p_l693_291882e2f9_0, local_t2p_l694_4663863b8a_1, local_t2p_l695_c036deef79_2, local_t2p_l696_cdc11a75b6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb, unit_64e3f6c26f55, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_39d7e9d9fb = True
    with state._heap.frame(state, (local_t2p_l693_291882e2f9_0, local_t2p_l694_4663863b8a_1, local_t2p_l695_c036deef79_2, local_t2p_l696_cdc11a75b6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l696_cdc11a75b6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l693_291882e2f9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l694_4663863b8a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l696_cdc11a75b6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_02155275df(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce602fa297 = True
    with state._heap.frame(state, (local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l761_f1fa3d661f_1.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe(state, local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe, unit_0c8101eb7a9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_900b36f2fe = True
    with state._heap.frame(state, (local_t2p_l778_53aa33fb10_0, local_t2p_l779_c8c1da2317_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l779_c8c1da2317_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("schema_8097")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l779_c8c1da2317_1.get()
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
                value_11 = local_t2p_l779_c8c1da2317_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l778_53aa33fb10_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99, invoke, clone, state._function_code(unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_84d1eb2f99), (state, capture0,))
                value_19 = _roots.keep(value_15(value_14))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48 = False
def fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14e6b28d48 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a9b7eb19f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f72db4167.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c06e50d17 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_parse")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea = False
def fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3201e80aea = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("safeParse")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960 = False
def fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_35a6dbe960 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("COMPILE_INVALID")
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
