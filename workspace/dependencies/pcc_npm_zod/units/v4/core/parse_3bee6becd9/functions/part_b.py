# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f = False
def fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f(state, local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3, local_t2p_l89_8ab40717a2_4, local_t2p_l90_7eadb0def4_5, local_t2p_l91_73f9084c56_6, local_t2p_l92_887e886a3b_7, local_t2p_l93_bae8f70828_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_36bc92ef753e, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_753baf1f7f = True
    with state._heap.frame(state, (local_t2p_l85_d19e62c43f_0, local_t2p_l86_e42fdd540d_1, local_t2p_l87_b8501ed3b0_2, local_t2p_l88_53a4f681e3_3, local_t2p_l89_8ab40717a2_4, local_t2p_l90_7eadb0def4_5, local_t2p_l91_73f9084c56_6, local_t2p_l92_887e886a3b_7, local_t2p_l93_bae8f70828_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("ctx")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l94_457d2acd90_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("result")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l95_83189293b8_16 = value_16
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l94_457d2acd90_12.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l92_887e886a3b_7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_21)
                if value_22:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_24)
                            local_t2p_l96_15cb31a92e_24 = value_24
                            _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l96_15cb31a92e_24
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l92_887e886a3b_7.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_27, value_29)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l96_15cb31a92e_24
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("async")
                            _stmt_stack[-1].append(value_33)
                            value_34 = False
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_36)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = local_t2p_l96_15cb31a92e_24
                        value_39 = value_38
                    value_23 = value_39
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_40)
                            local_t2p_l97_710aa6b62f_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l97_710aa6b62f_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("async")
                            _stmt_stack[-1].append(value_44)
                            value_45 = False
                            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = local_t2p_l97_710aa6b62f_40
                        value_50 = value_49
                    value_23 = value_50
                value_51 = _Cell(value_23)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l95_83189293b8_16
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l90_7eadb0def4_5.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("_zod")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l98_fb80d8a83a_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l98_fb80d8a83a_58
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = "run"
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                        _stmt_stack[-1].append(value_65)
                        local_t2p_l99_92f082e013_65 = value_65
                        _roots.scopes[-1].append(local_t2p_l99_92f082e013_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l98_fb80d8a83a_58
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = local_t2p_l99_92f082e013_65
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l100_b145b592de_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = local_t2p_l100_b145b592de_71
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = local_t2p_l98_fb80d8a83a_58
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l99_92f082e013_65
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_79 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l101_11840e347f_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l101_11840e347f_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l101_11840e347f_79
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("value")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l91_73f9084c56_6.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_85)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l101_11840e347f_79
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell("issues")
                                    _stmt_stack[-1].append(value_89)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_90 = _Vector([], 0)
                                            local_t2p_l102_cfdbf1cea5_90 = _roots.bind(_Cell(value_90))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_92 = _roots.keep(local_t2p_l102_cfdbf1cea5_90)
                                        value_93 = value_92
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_88, value_89, value_96)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_98 = local_t2p_l101_11840e347f_79
                                value_99 = value_98
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l94_457d2acd90_12.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_100, value_104], 2))
                            local_t2p_l103_c6600a5705_105 = _roots.bind(_Cell(value_105))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = _roots.keep(local_t2p_l103_c6600a5705_105)
                        value_108 = value_107
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_112)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_114 = local_t2p_l95_83189293b8_16
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("Promise")
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(True)
                _stmt_stack[-1].append(value_119)
                value_120 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_118, value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_117, value_121)
                value_123 = value_122
                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                if value_126:
                    _stmt_stack.append([])
                    try:
                        value_127 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("$ZodAsyncError")
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_130, value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        with _roots.heap.scope_context:
                            try:
                                value_134 = _Vector([], 0)
                                local_t2p_l104_7e36effbcb_134 = _roots.bind(_Cell(value_134))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_136 = _roots.keep(local_t2p_l104_7e36effbcb_134)
                            value_137 = value_136
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_133, value_138)
                        _stmt_stack[-1].append(value_139)
                        raise _Thrown("_exception_e18b50ad06c684", value_139, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_140 = local_t2p_l95_83189293b8_16
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("issues")
                _stmt_stack[-1].append(value_144)
                value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("length")
                _stmt_stack[-1].append(value_147)
                value_148 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_146, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                if value_150:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_151 = _Cell("e")
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(False)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_151, value_152)
                            _stmt_stack[-1].append(value_153)
                            local_t2p_l105_94afa48e74_153 = value_153
                            _roots.scopes[-1].append(local_t2p_l105_94afa48e74_153)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_155 = local_t2p_l105_94afa48e74_153
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_157 = local_t2p_l93_bae8f70828_8.get()
                                            local_t2p_l106_ce297db04e_157 = value_157
                                            _roots.scopes[-1].append(local_t2p_l106_ce297db04e_157)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_159 = local_t2p_l106_ce297db04e_157
                                        value_160 = value_159.tag
                                        value_161 = value_160 == 0
                                        value_162 = value_161
                                        if not value_161:
                                            value_163 = local_t2p_l106_ce297db04e_157
                                            value_164 = value_163.tag
                                            value_165 = value_164 == 1
                                            value_162 = value_165
                                        if value_162:
                                            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_167)
                                            value_166 = value_167
                                        else:
                                            value_168 = local_t2p_l106_ce297db04e_157
                                            value_169 = _Cell(value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell("Err")
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                            _stmt_stack[-1].append(value_171)
                                            value_166 = value_171
                                        value_172 = _roots.keep(value_166)
                                    local_t2p_l107_4e12ac27c8_172 = value_172
                                    _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_172)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_174 = local_t2p_l107_4e12ac27c8_172
                                value_175 = value_174.tag
                                value_176 = value_175 == 0
                                value_177 = value_176
                                if not value_176:
                                    value_178 = local_t2p_l107_4e12ac27c8_172
                                    value_179 = value_178.tag
                                    value_180 = value_179 == 1
                                    value_177 = value_180
                                if value_177:
                                    value_182 = local_t2p_l85_d19e62c43f_0.get()
                                    _stmt_stack[-1].append(value_182)
                                    value_181 = value_182
                                else:
                                    value_183 = local_t2p_l107_4e12ac27c8_172
                                    value_181 = value_183
                                value_184 = _roots.keep(value_181)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_186 = local_t2p_l95_83189293b8_16
                                            value_187 = _Cell(value_186)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            value_190 = _Cell("issues")
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_189, value_190)
                                            _stmt_stack[-1].append(value_191)
                                            local_t2p_l108_d9cd7b3475_191 = value_191
                                            _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_191)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_193 = local_t2p_l108_d9cd7b3475_191
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = "map"
                                            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell(value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_194, value_197)
                                            _stmt_stack[-1].append(value_198)
                                            local_t2p_l109_9cb708f1bd_198 = value_198
                                            _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_198)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_200 = local_t2p_l108_d9cd7b3475_191
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = local_t2p_l109_9cb708f1bd_198
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_201, value_203)
                                            _stmt_stack[-1].append(value_204)
                                            local_t2p_l110_ea352cdc7a_204 = value_204
                                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_204)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_206 = local_t2p_l110_ea352cdc7a_204
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = local_t2p_l108_d9cd7b3475_191
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l109_9cb708f1bd_198
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        def value_212():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_213 = _Cell("")
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(False)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(True)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = local_t2p_l94_457d2acd90_12.get()
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = _Cell(value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    def value_220(capture0):
                                                        def invoke(argument1, argument2, argument3, argument4):
                                                            return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_28f0725488(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                        def clone():
                                                            value_221 = capture0.get()
                                                            value_222 = _Cell(value_221)
                                                            return value_220(value_222)
                                                        return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_28f0725488, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_28f0725488), (state, capture0,))
                                                    value_223 = _roots.keep(value_220(value_219))
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_213, value_214, value_215, value_216, value_217, value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = _roots.keep(_Vector([value_226], 1))
                                                    local_t2p_l111_90fcc95819_227 = _roots.bind(_Cell(value_227))
                                                value_229 = _roots.keep(local_t2p_l111_90fcc95819_227)
                                                value_230 = value_229
                                            return value_230
                                        value_231 = _roots.keep(value_212())
                                        value_232 = _Cell(value_231)
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_207, value_209, value_211, value_232)
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = value_233
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = _roots.keep(_Vector([value_235], 1))
                                    local_t2p_l112_d2555c70f0_236 = _roots.bind(_Cell(value_236))
                                value_238 = _roots.keep(local_t2p_l112_d2555c70f0_236)
                                value_239 = value_238
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_185, value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_242)
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_244 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_245)
                                    _stmt_stack[-1].append(value_246)
                                    local_t2p_l113_2af19f2002_246 = value_246
                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_246)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_248 = local_t2p_l113_2af19f2002_246
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = "captureStackTrace"
                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                                    _stmt_stack[-1].append(value_253)
                                    local_t2p_l114_c1b047f1d0_253 = value_253
                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_253)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_255 = local_t2p_l113_2af19f2002_246
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l114_c1b047f1d0_253
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                                    _stmt_stack[-1].append(value_259)
                                    local_t2p_l115_7d3eede67d_259 = value_259
                                    _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_259)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_261 = local_t2p_l115_7d3eede67d_259
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = local_t2p_l113_2af19f2002_246
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l114_c1b047f1d0_253
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_267 = local_t2p_l105_94afa48e74_153
                                        value_268 = _Cell(value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell(value_269)
                                        _stmt_stack[-1].append(value_270)
                                        def value_271():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_272 = local_t2p_l93_bae8f70828_8.get()
                                                            local_t2p_l116_1b5eaeac14_272 = value_272
                                                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_272)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_274 = local_t2p_l116_1b5eaeac14_272
                                                        value_275 = value_274.tag
                                                        value_276 = value_275 == 0
                                                        value_277 = value_276
                                                        if not value_276:
                                                            value_278 = local_t2p_l116_1b5eaeac14_272
                                                            value_279 = value_278.tag
                                                            value_280 = value_279 == 1
                                                            value_277 = value_280
                                                        if value_277:
                                                            value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_282)
                                                            value_281 = value_282
                                                        else:
                                                            value_283 = local_t2p_l116_1b5eaeac14_272
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = _Cell("callee")
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_284, value_285)
                                                            _stmt_stack[-1].append(value_286)
                                                            value_281 = value_286
                                                        value_287 = _roots.keep(value_281)
                                                    local_t2p_l117_eddef7ff3e_287 = value_287
                                                    _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_287)
                                                value_289 = local_t2p_l117_eddef7ff3e_287
                                                value_290 = value_289.tag
                                                value_291 = value_290 == 0
                                                value_292 = value_291
                                                if not value_291:
                                                    value_293 = local_t2p_l117_eddef7ff3e_287
                                                    value_294 = value_293.tag
                                                    value_295 = value_294 == 1
                                                    value_292 = value_295
                                                if value_292:
                                                    value_297 = local_t2p_l86_e42fdd540d_1.get()
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = _Cell(value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_296 = value_299
                                                else:
                                                    value_300 = local_t2p_l117_eddef7ff3e_287
                                                    value_296 = value_300
                                                value_301 = _roots.keep(value_296)
                                            return value_301
                                        value_302 = _roots.keep(value_271())
                                        value_303 = _Cell(value_302)
                                        _stmt_stack[-1].append(value_303)
                                        value_304 = _roots.keep(_Vector([value_270, value_303], 2))
                                        local_t2p_l118_0f6ac37989_304 = _roots.bind(_Cell(value_304))
                                    value_306 = _roots.keep(local_t2p_l118_0f6ac37989_304)
                                    value_307 = value_306
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_308)
                                _stmt_stack[-1].append(value_309)
                                value_310 = value_309
                        _stmt_stack.append([])
                        try:
                            value_311 = local_t2p_l105_94afa48e74_153
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                            _stmt_stack[-1].append(value_313)
                            raise _Thrown("_exception_e18b50ad06c684", value_313, True)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_314 = local_t2p_l95_83189293b8_16
                value_315 = _Cell(value_314)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell("value")
                _stmt_stack[-1].append(value_318)
                value_319 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_317, value_318)
                _stmt_stack[-1].append(value_319)
                raise _Return(value_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_320)
                raise _Return(value_320)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39 = False
def fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39(state, local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39, unit_4d89f1d7a209, unit_9d4e3b4a2f2b, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_daf4131d39 = True
    with state._heap.frame(state, (local_t2p_l125_dfc203f750_0, local_t2p_l126_a538c967b7_1, local_t2p_l127_ca7e0756c7_2, local_t2p_l128_3a025aedb1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("fn")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l129_56603719a4_7 = value_7
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l129_56603719a4_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("fn")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(4.0)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("(schema, value, _ctx, _params) => {\n        const ctx = _ctx ? { ..._ctx, async: false } : { async: false };\n        const result = schema._zod.run({ value, issues: [] }, ctx);\n        if (result instanceof Promise) {\n            throw new core.$ZodAsyncError();\n        }\n        if (result.issues.length) {\n            const e = new (_params?.Err ?? _Err)(result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())));\n            util.captureStackTrace(e, _params?.callee ?? fn);\n            throw e;\n        }\n        return result.value;\n    }")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l128_3a025aedb1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l129_56603719a4_7
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                def value_20(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_21 = capture0.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        return value_20(value_23, value_25)
                    return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a7661d1fb3), (state, capture0, capture1,))
                value_26 = _roots.keep(value_20(value_17, value_19))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_11, value_12, value_13, value_14, value_15, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l129_56603719a4_7
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604(state, local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca62be9604 = True
    with state._heap.frame(state, (local_t2p_l134_a802cd0be7_0, local_t2p_l135_096085a258_1, local_t2p_l136_ae846fa7aa_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l136_ae846fa7aa_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed = False
def fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65bfb235ed = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l160_dba3228c45_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("e_1373")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l160_dba3228c45_2.get()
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
                value_12 = local_t2p_l160_dba3228c45_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l158_d72a5b5a82_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l159_6525af1b89_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_de95ae39b6), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8, unit_36bc92ef753e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fda5b77ad8 = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l174_40543aba3e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l175_9a4619eb6b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l176_e12fe5541c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09 = False
def fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, local_t2p_l207_f203ca8f52_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09, unit_89ba89eaf5d5, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_7 as unit_89ba89eaf5d5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64e3218b09 = True
    with state._heap.frame(state, (local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, local_t2p_l207_f203ca8f52_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l207_f203ca8f52_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l207_f203ca8f52_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("result_1191")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l207_f203ca8f52_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l205_1523613f66_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l206_5d7f623191_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_164045d242(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_164045d242, invoke, clone, state._function_code(unit_89ba89eaf5d5.fn____npm_cache_packages_e149b34141797f1bdf_164045d242), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d = False
def fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d, unit_64e3f6c26f55, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_d as unit_64e3f6c26f55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d024ce325d = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l421_8683cd7679_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l421_8683cd7679_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:3336:3342:parameterInput")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l421_8683cd7679_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l420_2323411c5e_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                        value_18 = _Cell(value_17)
                        return value_15(value_18)
                    return _Function(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295, invoke, clone, state._function_code(unit_64e3f6c26f55.fn____npm_cache_packages_e149b34141797f1bdf_d2ba36f295), (state, capture0,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9(state, local_t2p_l454_5c168e2a85_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9105ebdf9 = True
    with state._heap.frame(state, (local_t2p_l454_5c168e2a85_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l454_5c168e2a85_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a(state, local_t2p_l478_ae37251f97_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a, unit_a28d0c353178, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc7aca56a = True
    with state._heap.frame(state, (local_t2p_l478_ae37251f97_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:5566:5571:parameterInput")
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
                value_10 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b, invoke, clone, state._function_code(unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_d06b573e3b), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0(state, local_t2p_l623_9ee99d117b_0, local_t2p_l624_a8286437f2_1, local_t2p_l625_0c37b66775_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0, unit_02428befb117, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f407edff0 = True
    with state._heap.frame(state, (local_t2p_l623_9ee99d117b_0, local_t2p_l624_a8286437f2_1, local_t2p_l625_0c37b66775_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l625_0c37b66775_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l623_9ee99d117b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l625_0c37b66775_2.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("schema_7050")
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_13, value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l625_0c37b66775_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("value_7058")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l625_0c37b66775_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("_ctx_7065")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_parse_js:217")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("finalizeParams")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(2.0)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("function finalizeParams(callee, params) {\n    return { callee: params?.callee ?? callee, Err: params?.Err };\n}")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(True)
                        _stmt_stack[-1].append(value_32)
                        def value_33():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_33()
                            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_eaf95b5e0a), (state, ))
                        value_34 = _roots.keep(value_33())
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_27, value_28, value_29, value_30, value_31, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_40 = local_t2p_l624_a8286437f2_1.get()
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = local_t2p_l625_0c37b66775_2.get()
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell("_params_7071")
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _roots.keep(_Vector([value_43, value_48], 2))
                                local_t2p_l626_61cc1c48af_49 = _roots.bind(_Cell(value_49))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = _roots.keep(local_t2p_l626_61cc1c48af_49)
                            value_52 = value_51
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("finalizeParams")
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(True)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_37, value_39, value_53, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_16, value_21, value_26, value_57], 4))
                        local_t2p_l627_ec02110cf1_58 = _roots.bind(_Cell(value_58))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l627_ec02110cf1_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_62, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l625_0c37b66775_2.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l623_9ee99d117b_0.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l624_a8286437f2_1.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1):
                    def invoke(argument2):
                        return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        return value_74(value_76, value_78)
                    return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_c9722a29f0), (state, capture0, capture1,))
                value_79 = _roots.keep(value_74(value_71, value_73))
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_80)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1(state, local_t2p_l706_09657225a7_0, local_t2p_l707_808941561b_1, local_t2p_l708_5e30f2c0b4_2, local_t2p_l709_b1faa52625_3, local_t2p_l710_4392852b6a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1, unit_c5fed1039dd5, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56d7e5b3c1 = True
    with state._heap.frame(state, (local_t2p_l706_09657225a7_0, local_t2p_l707_808941561b_1, local_t2p_l708_5e30f2c0b4_2, local_t2p_l709_b1faa52625_3, local_t2p_l710_4392852b6a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l706_09657225a7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l710_4392852b6a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l707_808941561b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l708_5e30f2c0b4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l710_4392852b6a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l710_4392852b6a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l710_4392852b6a_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_40413071db(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef(state, local_t2p_l733_6213e045f8_0, local_t2p_l734_5594816b35_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef, unit_a28d0c353178, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef = True
    with state._heap.frame(state, (local_t2p_l733_6213e045f8_0, local_t2p_l734_5594816b35_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l734_5594816b35_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("ctx_7828")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("ctx")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l734_5594816b35_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l733_6213e045f8_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                        value_16 = _Cell(value_15)
                        return value_13(value_16)
                    return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_1057c8efb5), (state, capture0,))
                value_17 = _roots.keep(value_13(value_12))
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_18)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb798ca7f2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("parse")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bb6f1b2f8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_safeParse")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_508ba78604 = False
def fn____npm_cache_packages_e149b34141797f1bdf_508ba78604(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_508ba78604"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_508ba78604, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_508ba78604:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_508ba78604 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("_safeParseAsync")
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
