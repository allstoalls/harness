# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901 = False
def fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901(state, local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901, unit_3b63b15b2615, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_628aaa8901 = True
    with state._heap.frame(state, (local_t2p_l159_6525af1b89_0, local_t2p_l160_dba3228c45_1, local_t2p_l161_56399994a4_2, local_t2p_l162_8080691cd2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l159_6525af1b89_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l160_dba3228c45_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l162_8080691cd2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_80e7e0855e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, local_t2p_l292_88a9b18506_5, local_t2p_l293_f687b2b006_6, local_t2p_l294_45012bf809_7, local_t2p_l295_2000fa4f39_8, local_t2p_l296_e9b6d1fa5b_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281 = True
    with state._heap.frame(state, (local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, local_t2p_l292_88a9b18506_5, local_t2p_l293_f687b2b006_6, local_t2p_l294_45012bf809_7, local_t2p_l295_2000fa4f39_8, local_t2p_l296_e9b6d1fa5b_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("input")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l297_2848b409cc_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l297_2848b409cc_13.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l296_e9b6d1fa5b_9.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("value")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                value_23 = local_t2p_l289_4cb4af9464_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_26)
                if value_27:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = _Cell("Number")
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(True)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l298_485020c907_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l298_485020c907_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l298_485020c907_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = "isInteger"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l299_75376850f1_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l299_75376850f1_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l298_485020c907_30
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l299_75376850f1_37
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l300_5837fcac6d_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = local_t2p_l300_5837fcac6d_43
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l298_485020c907_30
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l299_75376850f1_37
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l297_2848b409cc_13.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_54], 1))
                                    local_t2p_l301_ffbfeb1fe0_55 = _roots.bind(_Cell(value_55))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l301_ffbfeb1fe0_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                        value_64 = not (value_63)
                        value_65 = value_64
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                        if value_68:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_69 = local_t2p_l296_e9b6d1fa5b_9.get()
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = _Cell("issues")
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                        _stmt_stack[-1].append(value_72)
                                        local_t2p_l302_10e8864d93_72 = value_72
                                        _roots.scopes[-1].append(local_t2p_l302_10e8864d93_72)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_74 = local_t2p_l302_10e8864d93_72
                                        value_75 = _Cell(value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = "push"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                                        _stmt_stack[-1].append(value_79)
                                        local_t2p_l303_3e82642130_79 = value_79
                                        _roots.scopes[-1].append(local_t2p_l303_3e82642130_79)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_81 = local_t2p_l302_10e8864d93_72
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = local_t2p_l303_3e82642130_79
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        local_t2p_l304_f7bf752b09_85 = value_85
                                        _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_85)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_87 = local_t2p_l304_f7bf752b09_85
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l302_10e8864d93_72
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l303_3e82642130_79
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_93():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_94)
                                                        local_t2p_l305_b60955803d_94 = value_94
                                                        _roots.scopes[-1].append(local_t2p_l305_b60955803d_94)
                                                    with _roots.heap.statement_context:
                                                        value_96 = local_t2p_l305_b60955803d_94
                                                        value_97 = _Cell(value_96)
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = local_t2p_l290_3751000242_3.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_102)
                                                    with _roots.heap.statement_context:
                                                        value_104 = local_t2p_l305_b60955803d_94
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell("format")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = local_t2p_l288_8122bdc4d3_1.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell("format")
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_111)
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l305_b60955803d_94
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell("code")
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = "invalid_type"
                                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_118)
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l305_b60955803d_94
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell("continue")
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = False
                                                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_123,))
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = _Cell(value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_121, value_122, value_125)
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l305_b60955803d_94
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell("input")
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = local_t2p_l297_2848b409cc_13.get()
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_133)
                                                    with _roots.heap.statement_context:
                                                        value_135 = local_t2p_l305_b60955803d_94
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = local_t2p_l287_01dde00aec_0.get()
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(value_138)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_136, value_137, value_139)
                                                    value_141 = local_t2p_l305_b60955803d_94
                                                    value_142 = value_141
                                                return value_142
                                            value_143 = _roots.keep(value_93())
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _roots.keep(_Vector([value_144], 1))
                                            local_t2p_l306_e215249c92_145 = _roots.bind(_Cell(value_145))
                                        value_147 = _roots.keep(local_t2p_l306_e215249c92_145)
                                        value_148 = value_147
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = value_150
                            try:
                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_152)
                                return value_152
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_153 = _Cell("Number")
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(True)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_153, value_154)
                                _stmt_stack[-1].append(value_155)
                                local_t2p_l307_165bfd6498_155 = value_155
                                _roots.scopes[-1].append(local_t2p_l307_165bfd6498_155)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_157 = local_t2p_l307_165bfd6498_155
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = "isSafeInteger"
                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l308_3e54626ab3_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_162)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l307_165bfd6498_155
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l308_3e54626ab3_162
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l309_1a90556cb8_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_170 = local_t2p_l309_1a90556cb8_168
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l307_165bfd6498_155
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l308_3e54626ab3_162
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_176 = local_t2p_l297_2848b409cc_13.get()
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _roots.keep(_Vector([value_179], 1))
                                    local_t2p_l310_3975a271aa_180 = _roots.bind(_Cell(value_180))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_182 = _roots.keep(local_t2p_l310_3975a271aa_180)
                                value_183 = value_182
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = value_185
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                        value_189 = not (value_188)
                        value_190 = value_189
                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_190,))
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_192)
                        if value_193:
                            with _roots.heap.statement_context:
                                value_194 = local_t2p_l297_2848b409cc_13.get()
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = _Cell(value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = 0.0
                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_198,))
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell(value_199)
                                _stmt_stack[-1].append(value_200)
                                value_201 = _Cell("Gt")
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_197, value_200, value_201)
                                value_203 = value_202
                                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                                _stmt_stack[-1].append(value_204)
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                if value_206:
                                    with _roots.heap.statement_context:
                                        def value_207():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_208 = local_t2p_l296_e9b6d1fa5b_9.get()
                                                    _stmt_stack[-1].append(value_208)
                                                    value_209 = _Cell(value_208)
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                    local_t2p_l311_53ad2dc0e0_211 = value_211
                                                    _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_211)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_213 = local_t2p_l311_53ad2dc0e0_211
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = "push"
                                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_214, value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    local_t2p_l312_ab6f8b126c_218 = value_218
                                                    _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_218)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_220 = local_t2p_l311_53ad2dc0e0_211
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = local_t2p_l312_ab6f8b126c_218
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_221, value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    local_t2p_l313_f74b5ddcdd_224 = value_224
                                                    _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_224)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_226 = local_t2p_l313_f74b5ddcdd_224
                                                value_227 = _Cell(value_226)
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = local_t2p_l311_53ad2dc0e0_211
                                                value_229 = _Cell(value_228)
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = local_t2p_l312_ab6f8b126c_218
                                                value_231 = _Cell(value_230)
                                                _stmt_stack[-1].append(value_231)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_232 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_232)
                                                                local_t2p_l314_1c638b37ab_232 = value_232
                                                                _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_232)
                                                            with _roots.heap.statement_context:
                                                                value_234 = local_t2p_l314_1c638b37ab_232
                                                                value_235 = _Cell(value_234)
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = _Cell("input")
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = local_t2p_l297_2848b409cc_13.get()
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = _Cell(value_237)
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = _Cell(value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_235, value_236, value_240)
                                                            with _roots.heap.statement_context:
                                                                value_242 = local_t2p_l314_1c638b37ab_232
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = _Cell("code")
                                                                _stmt_stack[-1].append(value_244)
                                                                value_245 = "too_big"
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_243, value_244, value_247)
                                                            with _roots.heap.statement_context:
                                                                value_249 = local_t2p_l314_1c638b37ab_232
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell("Number")
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell(True)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_252, value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell("MAX_SAFE_INTEGER")
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_255, value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = _Cell(value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_250, value_251, value_258)
                                                            with _roots.heap.statement_context:
                                                                value_260 = local_t2p_l314_1c638b37ab_232
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = _Cell("note")
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = "Integers must be within the safe integer range."
                                                                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_265)
                                                            with _roots.heap.statement_context:
                                                                value_267 = local_t2p_l314_1c638b37ab_232
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = local_t2p_l287_01dde00aec_0.get()
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = _Cell(value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_268, value_269, value_271)
                                                            with _roots.heap.statement_context:
                                                                value_273 = local_t2p_l314_1c638b37ab_232
                                                                value_274 = _Cell(value_273)
                                                                _stmt_stack[-1].append(value_274)
                                                                value_275 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = local_t2p_l290_3751000242_3.get()
                                                                _stmt_stack[-1].append(value_276)
                                                                value_277 = _Cell(value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell(value_278)
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_274, value_275, value_279)
                                                            with _roots.heap.statement_context:
                                                                value_281 = local_t2p_l314_1c638b37ab_232
                                                                value_282 = _Cell(value_281)
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = _Cell("inclusive")
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = True
                                                                value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_284,))
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = _Cell(value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_282, value_283, value_286)
                                                            with _roots.heap.statement_context:
                                                                value_288 = local_t2p_l314_1c638b37ab_232
                                                                value_289 = _Cell(value_288)
                                                                _stmt_stack[-1].append(value_289)
                                                                value_290 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = local_t2p_l288_8122bdc4d3_1.get()
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_292, value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = _Cell(value_294)
                                                                _stmt_stack[-1].append(value_295)
                                                                value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_295)
                                                                value_297 = not (value_296)
                                                                value_298 = value_297
                                                                value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_298,))
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_289, value_290, value_300)
                                                            value_302 = local_t2p_l314_1c638b37ab_232
                                                            value_303 = value_302
                                                        value_304 = _Cell(value_303)
                                                        _stmt_stack[-1].append(value_304)
                                                        value_305 = _roots.keep(_Vector([value_304], 1))
                                                        local_t2p_l315_124c45f2b1_305 = _roots.bind(_Cell(value_305))
                                                    value_307 = _roots.keep(local_t2p_l315_124c45f2b1_305)
                                                    value_308 = value_307
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_227, value_229, value_231, value_309)
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = value_310
                                            return value_311
                                        value_312 = _roots.keep(value_207())
                                else:
                                    with _roots.heap.statement_context:
                                        def value_313():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_314 = local_t2p_l296_e9b6d1fa5b_9.get()
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = _Cell(value_314)
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_316)
                                                    value_317 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_315, value_316)
                                                    _stmt_stack[-1].append(value_317)
                                                    local_t2p_l316_152145f1e3_317 = value_317
                                                    _roots.scopes[-1].append(local_t2p_l316_152145f1e3_317)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_319 = local_t2p_l316_152145f1e3_317
                                                    value_320 = _Cell(value_319)
                                                    _stmt_stack[-1].append(value_320)
                                                    value_321 = "push"
                                                    value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                                    _stmt_stack[-1].append(value_322)
                                                    value_323 = _Cell(value_322)
                                                    _stmt_stack[-1].append(value_323)
                                                    value_324 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_320, value_323)
                                                    _stmt_stack[-1].append(value_324)
                                                    local_t2p_l317_421895d534_324 = value_324
                                                    _roots.scopes[-1].append(local_t2p_l317_421895d534_324)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_326 = local_t2p_l316_152145f1e3_317
                                                    value_327 = _Cell(value_326)
                                                    _stmt_stack[-1].append(value_327)
                                                    value_328 = local_t2p_l317_421895d534_324
                                                    value_329 = _Cell(value_328)
                                                    _stmt_stack[-1].append(value_329)
                                                    value_330 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_327, value_329)
                                                    _stmt_stack[-1].append(value_330)
                                                    local_t2p_l318_9016ab678c_330 = value_330
                                                    _roots.scopes[-1].append(local_t2p_l318_9016ab678c_330)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_332 = local_t2p_l318_9016ab678c_330
                                                value_333 = _Cell(value_332)
                                                _stmt_stack[-1].append(value_333)
                                                value_334 = local_t2p_l316_152145f1e3_317
                                                value_335 = _Cell(value_334)
                                                _stmt_stack[-1].append(value_335)
                                                value_336 = local_t2p_l317_421895d534_324
                                                value_337 = _Cell(value_336)
                                                _stmt_stack[-1].append(value_337)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_338 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_338)
                                                                local_t2p_l319_55f9447d0a_338 = value_338
                                                                _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_338)
                                                            with _roots.heap.statement_context:
                                                                value_340 = local_t2p_l319_55f9447d0a_338
                                                                value_341 = _Cell(value_340)
                                                                _stmt_stack[-1].append(value_341)
                                                                value_342 = _Cell("input")
                                                                _stmt_stack[-1].append(value_342)
                                                                value_343 = local_t2p_l297_2848b409cc_13.get()
                                                                _stmt_stack[-1].append(value_343)
                                                                value_344 = _Cell(value_343)
                                                                _stmt_stack[-1].append(value_344)
                                                                value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                                                _stmt_stack[-1].append(value_345)
                                                                value_346 = _Cell(value_345)
                                                                _stmt_stack[-1].append(value_346)
                                                                value_347 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_341, value_342, value_346)
                                                            with _roots.heap.statement_context:
                                                                value_348 = local_t2p_l319_55f9447d0a_338
                                                                value_349 = _Cell(value_348)
                                                                _stmt_stack[-1].append(value_349)
                                                                value_350 = _Cell("code")
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = "too_small"
                                                                value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = _Cell(value_352)
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_349, value_350, value_353)
                                                            with _roots.heap.statement_context:
                                                                value_355 = local_t2p_l319_55f9447d0a_338
                                                                value_356 = _Cell(value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                value_357 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_357)
                                                                value_358 = _Cell("Number")
                                                                _stmt_stack[-1].append(value_358)
                                                                value_359 = _Cell(True)
                                                                _stmt_stack[-1].append(value_359)
                                                                value_360 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_358, value_359)
                                                                _stmt_stack[-1].append(value_360)
                                                                value_361 = _Cell(value_360)
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = _Cell("MIN_SAFE_INTEGER")
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_361, value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = _Cell(value_363)
                                                                _stmt_stack[-1].append(value_364)
                                                                value_365 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_356, value_357, value_364)
                                                            with _roots.heap.statement_context:
                                                                value_366 = local_t2p_l319_55f9447d0a_338
                                                                value_367 = _Cell(value_366)
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = _Cell("note")
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = "Integers must be within the safe integer range."
                                                                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                                                                _stmt_stack[-1].append(value_370)
                                                                value_371 = _Cell(value_370)
                                                                _stmt_stack[-1].append(value_371)
                                                                value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_367, value_368, value_371)
                                                            with _roots.heap.statement_context:
                                                                value_373 = local_t2p_l319_55f9447d0a_338
                                                                value_374 = _Cell(value_373)
                                                                _stmt_stack[-1].append(value_374)
                                                                value_375 = _Cell("inst")
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = local_t2p_l287_01dde00aec_0.get()
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = _Cell(value_376)
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_374, value_375, value_377)
                                                            with _roots.heap.statement_context:
                                                                value_379 = local_t2p_l319_55f9447d0a_338
                                                                value_380 = _Cell(value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                value_381 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_381)
                                                                value_382 = local_t2p_l290_3751000242_3.get()
                                                                _stmt_stack[-1].append(value_382)
                                                                value_383 = _Cell(value_382)
                                                                _stmt_stack[-1].append(value_383)
                                                                value_384 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_383)
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = _Cell(value_384)
                                                                _stmt_stack[-1].append(value_385)
                                                                value_386 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_380, value_381, value_385)
                                                            with _roots.heap.statement_context:
                                                                value_387 = local_t2p_l319_55f9447d0a_338
                                                                value_388 = _Cell(value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = _Cell("inclusive")
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = True
                                                                value_391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_390,))
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = _Cell(value_391)
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_388, value_389, value_392)
                                                            with _roots.heap.statement_context:
                                                                value_394 = local_t2p_l319_55f9447d0a_338
                                                                value_395 = _Cell(value_394)
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell("continue")
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = local_t2p_l288_8122bdc4d3_1.get()
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = _Cell(value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = _Cell("abort")
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_398, value_399)
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = _Cell(value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_401)
                                                                value_403 = not (value_402)
                                                                value_404 = value_403
                                                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                                _stmt_stack[-1].append(value_405)
                                                                value_406 = _Cell(value_405)
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_395, value_396, value_406)
                                                            value_408 = local_t2p_l319_55f9447d0a_338
                                                            value_409 = value_408
                                                        value_410 = _Cell(value_409)
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = _roots.keep(_Vector([value_410], 1))
                                                        local_t2p_l320_011cf9de93_411 = _roots.bind(_Cell(value_411))
                                                    value_413 = _roots.keep(local_t2p_l320_011cf9de93_411)
                                                    value_414 = value_413
                                                value_415 = _Cell(value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_333, value_335, value_337, value_415)
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = value_416
                                            return value_417
                                        value_418 = _roots.keep(value_313())
                            try:
                                value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_419)
                                return value_419
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_420 = local_t2p_l297_2848b409cc_13.get()
                _stmt_stack[-1].append(value_420)
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = local_t2p_l291_5809a249c8_4.get()
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = _Cell("Lt")
                _stmt_stack[-1].append(value_428)
                value_429 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_423, value_427, value_428)
                value_430 = value_429
                value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_430,))
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_432)
                if value_433:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_434 = local_t2p_l296_e9b6d1fa5b_9.get()
                                _stmt_stack[-1].append(value_434)
                                value_435 = _Cell(value_434)
                                _stmt_stack[-1].append(value_435)
                                value_436 = _Cell("issues")
                                _stmt_stack[-1].append(value_436)
                                value_437 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_435, value_436)
                                _stmt_stack[-1].append(value_437)
                                local_t2p_l321_fbd27d887b_437 = value_437
                                _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_437)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_439 = local_t2p_l321_fbd27d887b_437
                                value_440 = _Cell(value_439)
                                _stmt_stack[-1].append(value_440)
                                value_441 = "push"
                                value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                                _stmt_stack[-1].append(value_442)
                                value_443 = _Cell(value_442)
                                _stmt_stack[-1].append(value_443)
                                value_444 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_440, value_443)
                                _stmt_stack[-1].append(value_444)
                                local_t2p_l322_de35ee4485_444 = value_444
                                _roots.scopes[-1].append(local_t2p_l322_de35ee4485_444)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_446 = local_t2p_l321_fbd27d887b_437
                                value_447 = _Cell(value_446)
                                _stmt_stack[-1].append(value_447)
                                value_448 = local_t2p_l322_de35ee4485_444
                                value_449 = _Cell(value_448)
                                _stmt_stack[-1].append(value_449)
                                value_450 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_447, value_449)
                                _stmt_stack[-1].append(value_450)
                                local_t2p_l323_ed570822ba_450 = value_450
                                _roots.scopes[-1].append(local_t2p_l323_ed570822ba_450)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_452 = local_t2p_l323_ed570822ba_450
                            value_453 = _Cell(value_452)
                            _stmt_stack[-1].append(value_453)
                            value_454 = local_t2p_l321_fbd27d887b_437
                            value_455 = _Cell(value_454)
                            _stmt_stack[-1].append(value_455)
                            value_456 = local_t2p_l322_de35ee4485_444
                            value_457 = _Cell(value_456)
                            _stmt_stack[-1].append(value_457)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_458 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_458)
                                            local_t2p_l324_b4cf9a5979_458 = value_458
                                            _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_458)
                                        with _roots.heap.statement_context:
                                            value_460 = local_t2p_l324_b4cf9a5979_458
                                            value_461 = _Cell(value_460)
                                            _stmt_stack[-1].append(value_461)
                                            value_462 = _Cell("origin")
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = "number"
                                            value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                                            _stmt_stack[-1].append(value_464)
                                            value_465 = _Cell(value_464)
                                            _stmt_stack[-1].append(value_465)
                                            value_466 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_461, value_462, value_465)
                                        with _roots.heap.statement_context:
                                            value_467 = local_t2p_l324_b4cf9a5979_458
                                            value_468 = _Cell(value_467)
                                            _stmt_stack[-1].append(value_468)
                                            value_469 = _Cell("input")
                                            _stmt_stack[-1].append(value_469)
                                            value_470 = local_t2p_l297_2848b409cc_13.get()
                                            _stmt_stack[-1].append(value_470)
                                            value_471 = _Cell(value_470)
                                            _stmt_stack[-1].append(value_471)
                                            value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471)
                                            _stmt_stack[-1].append(value_472)
                                            value_473 = _Cell(value_472)
                                            _stmt_stack[-1].append(value_473)
                                            value_474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_468, value_469, value_473)
                                        with _roots.heap.statement_context:
                                            value_475 = local_t2p_l324_b4cf9a5979_458
                                            value_476 = _Cell(value_475)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = _Cell("code")
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = "too_small"
                                            value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_478,))
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = _Cell(value_479)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_476, value_477, value_480)
                                        with _roots.heap.statement_context:
                                            value_482 = local_t2p_l324_b4cf9a5979_458
                                            value_483 = _Cell(value_482)
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = _Cell("minimum")
                                            _stmt_stack[-1].append(value_484)
                                            value_485 = local_t2p_l291_5809a249c8_4.get()
                                            _stmt_stack[-1].append(value_485)
                                            value_486 = _Cell(value_485)
                                            _stmt_stack[-1].append(value_486)
                                            value_487 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_486)
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = _Cell(value_487)
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_483, value_484, value_488)
                                        with _roots.heap.statement_context:
                                            value_490 = local_t2p_l324_b4cf9a5979_458
                                            value_491 = _Cell(value_490)
                                            _stmt_stack[-1].append(value_491)
                                            value_492 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_492)
                                            value_493 = True
                                            value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_493,))
                                            _stmt_stack[-1].append(value_494)
                                            value_495 = _Cell(value_494)
                                            _stmt_stack[-1].append(value_495)
                                            value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_491, value_492, value_495)
                                        with _roots.heap.statement_context:
                                            value_497 = local_t2p_l324_b4cf9a5979_458
                                            value_498 = _Cell(value_497)
                                            _stmt_stack[-1].append(value_498)
                                            value_499 = _Cell("inst")
                                            _stmt_stack[-1].append(value_499)
                                            value_500 = local_t2p_l287_01dde00aec_0.get()
                                            _stmt_stack[-1].append(value_500)
                                            value_501 = _Cell(value_500)
                                            _stmt_stack[-1].append(value_501)
                                            value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_498, value_499, value_501)
                                        with _roots.heap.statement_context:
                                            value_503 = local_t2p_l324_b4cf9a5979_458
                                            value_504 = _Cell(value_503)
                                            _stmt_stack[-1].append(value_504)
                                            value_505 = _Cell("continue")
                                            _stmt_stack[-1].append(value_505)
                                            value_506 = local_t2p_l288_8122bdc4d3_1.get()
                                            _stmt_stack[-1].append(value_506)
                                            value_507 = _Cell(value_506)
                                            _stmt_stack[-1].append(value_507)
                                            value_508 = _Cell("abort")
                                            _stmt_stack[-1].append(value_508)
                                            value_509 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_507, value_508)
                                            _stmt_stack[-1].append(value_509)
                                            value_510 = _Cell(value_509)
                                            _stmt_stack[-1].append(value_510)
                                            value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_510)
                                            value_512 = not (value_511)
                                            value_513 = value_512
                                            value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_513,))
                                            _stmt_stack[-1].append(value_514)
                                            value_515 = _Cell(value_514)
                                            _stmt_stack[-1].append(value_515)
                                            value_516 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_504, value_505, value_515)
                                        value_517 = local_t2p_l324_b4cf9a5979_458
                                        value_518 = value_517
                                    value_519 = _Cell(value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _roots.keep(_Vector([value_519], 1))
                                    local_t2p_l325_70cef00322_520 = _roots.bind(_Cell(value_520))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_522 = _roots.keep(local_t2p_l325_70cef00322_520)
                                value_523 = value_522
                            value_524 = _Cell(value_523)
                            _stmt_stack[-1].append(value_524)
                            value_525 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_453, value_455, value_457, value_524)
                            _stmt_stack[-1].append(value_525)
                            value_526 = value_525
                    except (_Return, _Thrown) as _stmt_error:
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
                value_527 = local_t2p_l297_2848b409cc_13.get()
                _stmt_stack[-1].append(value_527)
                value_528 = _Cell(value_527)
                _stmt_stack[-1].append(value_528)
                value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = _Cell(value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = local_t2p_l292_88a9b18506_5.get()
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell(value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell(value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell("Gt")
                _stmt_stack[-1].append(value_535)
                value_536 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_530, value_534, value_535)
                value_537 = value_536
                value_538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_537,))
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                value_540 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_539)
                if value_540:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_541 = local_t2p_l296_e9b6d1fa5b_9.get()
                                _stmt_stack[-1].append(value_541)
                                value_542 = _Cell(value_541)
                                _stmt_stack[-1].append(value_542)
                                value_543 = _Cell("issues")
                                _stmt_stack[-1].append(value_543)
                                value_544 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_542, value_543)
                                _stmt_stack[-1].append(value_544)
                                local_t2p_l326_c078a6d1d4_544 = value_544
                                _roots.scopes[-1].append(local_t2p_l326_c078a6d1d4_544)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_546 = local_t2p_l326_c078a6d1d4_544
                                value_547 = _Cell(value_546)
                                _stmt_stack[-1].append(value_547)
                                value_548 = "push"
                                value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_548,))
                                _stmt_stack[-1].append(value_549)
                                value_550 = _Cell(value_549)
                                _stmt_stack[-1].append(value_550)
                                value_551 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_547, value_550)
                                _stmt_stack[-1].append(value_551)
                                local_t2p_l327_e6eb69a503_551 = value_551
                                _roots.scopes[-1].append(local_t2p_l327_e6eb69a503_551)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_553 = local_t2p_l326_c078a6d1d4_544
                                value_554 = _Cell(value_553)
                                _stmt_stack[-1].append(value_554)
                                value_555 = local_t2p_l327_e6eb69a503_551
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_554, value_556)
                                _stmt_stack[-1].append(value_557)
                                local_t2p_l328_670452ffce_557 = value_557
                                _roots.scopes[-1].append(local_t2p_l328_670452ffce_557)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_559 = local_t2p_l328_670452ffce_557
                            value_560 = _Cell(value_559)
                            _stmt_stack[-1].append(value_560)
                            value_561 = local_t2p_l326_c078a6d1d4_544
                            value_562 = _Cell(value_561)
                            _stmt_stack[-1].append(value_562)
                            value_563 = local_t2p_l327_e6eb69a503_551
                            value_564 = _Cell(value_563)
                            _stmt_stack[-1].append(value_564)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_565 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_565)
                                            local_t2p_l329_66e44cccec_565 = value_565
                                            _roots.scopes[-1].append(local_t2p_l329_66e44cccec_565)
                                        with _roots.heap.statement_context:
                                            value_567 = local_t2p_l329_66e44cccec_565
                                            value_568 = _Cell(value_567)
                                            _stmt_stack[-1].append(value_568)
                                            value_569 = _Cell("origin")
                                            _stmt_stack[-1].append(value_569)
                                            value_570 = "number"
                                            value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                            _stmt_stack[-1].append(value_571)
                                            value_572 = _Cell(value_571)
                                            _stmt_stack[-1].append(value_572)
                                            value_573 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_568, value_569, value_572)
                                        with _roots.heap.statement_context:
                                            value_574 = local_t2p_l329_66e44cccec_565
                                            value_575 = _Cell(value_574)
                                            _stmt_stack[-1].append(value_575)
                                            value_576 = _Cell("input")
                                            _stmt_stack[-1].append(value_576)
                                            value_577 = local_t2p_l297_2848b409cc_13.get()
                                            _stmt_stack[-1].append(value_577)
                                            value_578 = _Cell(value_577)
                                            _stmt_stack[-1].append(value_578)
                                            value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_578)
                                            _stmt_stack[-1].append(value_579)
                                            value_580 = _Cell(value_579)
                                            _stmt_stack[-1].append(value_580)
                                            value_581 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_575, value_576, value_580)
                                        with _roots.heap.statement_context:
                                            value_582 = local_t2p_l329_66e44cccec_565
                                            value_583 = _Cell(value_582)
                                            _stmt_stack[-1].append(value_583)
                                            value_584 = _Cell("code")
                                            _stmt_stack[-1].append(value_584)
                                            value_585 = "too_big"
                                            value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
                                            _stmt_stack[-1].append(value_586)
                                            value_587 = _Cell(value_586)
                                            _stmt_stack[-1].append(value_587)
                                            value_588 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_583, value_584, value_587)
                                        with _roots.heap.statement_context:
                                            value_589 = local_t2p_l329_66e44cccec_565
                                            value_590 = _Cell(value_589)
                                            _stmt_stack[-1].append(value_590)
                                            value_591 = _Cell("maximum")
                                            _stmt_stack[-1].append(value_591)
                                            value_592 = local_t2p_l292_88a9b18506_5.get()
                                            _stmt_stack[-1].append(value_592)
                                            value_593 = _Cell(value_592)
                                            _stmt_stack[-1].append(value_593)
                                            value_594 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_593)
                                            _stmt_stack[-1].append(value_594)
                                            value_595 = _Cell(value_594)
                                            _stmt_stack[-1].append(value_595)
                                            value_596 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_590, value_591, value_595)
                                        with _roots.heap.statement_context:
                                            value_597 = local_t2p_l329_66e44cccec_565
                                            value_598 = _Cell(value_597)
                                            _stmt_stack[-1].append(value_598)
                                            value_599 = _Cell("inclusive")
                                            _stmt_stack[-1].append(value_599)
                                            value_600 = True
                                            value_601 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_600,))
                                            _stmt_stack[-1].append(value_601)
                                            value_602 = _Cell(value_601)
                                            _stmt_stack[-1].append(value_602)
                                            value_603 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_598, value_599, value_602)
                                        with _roots.heap.statement_context:
                                            value_604 = local_t2p_l329_66e44cccec_565
                                            value_605 = _Cell(value_604)
                                            _stmt_stack[-1].append(value_605)
                                            value_606 = _Cell("inst")
                                            _stmt_stack[-1].append(value_606)
                                            value_607 = local_t2p_l287_01dde00aec_0.get()
                                            _stmt_stack[-1].append(value_607)
                                            value_608 = _Cell(value_607)
                                            _stmt_stack[-1].append(value_608)
                                            value_609 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_605, value_606, value_608)
                                        with _roots.heap.statement_context:
                                            value_610 = local_t2p_l329_66e44cccec_565
                                            value_611 = _Cell(value_610)
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = _Cell("continue")
                                            _stmt_stack[-1].append(value_612)
                                            value_613 = local_t2p_l288_8122bdc4d3_1.get()
                                            _stmt_stack[-1].append(value_613)
                                            value_614 = _Cell(value_613)
                                            _stmt_stack[-1].append(value_614)
                                            value_615 = _Cell("abort")
                                            _stmt_stack[-1].append(value_615)
                                            value_616 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_614, value_615)
                                            _stmt_stack[-1].append(value_616)
                                            value_617 = _Cell(value_616)
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_617)
                                            value_619 = not (value_618)
                                            value_620 = value_619
                                            value_621 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_620,))
                                            _stmt_stack[-1].append(value_621)
                                            value_622 = _Cell(value_621)
                                            _stmt_stack[-1].append(value_622)
                                            value_623 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_611, value_612, value_622)
                                        value_624 = local_t2p_l329_66e44cccec_565
                                        value_625 = value_624
                                    value_626 = _Cell(value_625)
                                    _stmt_stack[-1].append(value_626)
                                    value_627 = _roots.keep(_Vector([value_626], 1))
                                    local_t2p_l330_a7a556d2e6_627 = _roots.bind(_Cell(value_627))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_629 = _roots.keep(local_t2p_l330_a7a556d2e6_627)
                                value_630 = value_629
                            value_631 = _Cell(value_630)
                            _stmt_stack[-1].append(value_631)
                            value_632 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_560, value_562, value_564, value_631)
                            _stmt_stack[-1].append(value_632)
                            value_633 = value_632
                    except (_Return, _Thrown) as _stmt_error:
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
                value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_634)
                return value_634
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c(state, local_t2p_l429_566fb868c4_0, local_t2p_l430_688a88d892_1, local_t2p_l431_a3c7a6ae7b_2, local_t2p_l432_a407c87dff_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c, unit_1ecf3afdf6fe, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a36619b8c = True
    with state._heap.frame(state, (local_t2p_l429_566fb868c4_0, local_t2p_l430_688a88d892_1, local_t2p_l431_a3c7a6ae7b_2, local_t2p_l432_a407c87dff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l432_a407c87dff_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l429_566fb868c4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l430_688a88d892_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l432_a407c87dff_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l432_a407c87dff_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_46a28455cb(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677 = False
def fn____npm_cache_packages_e149b34141797f1bdf_97497db677(state, local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97497db677"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677, unit_24be71d3a32a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97497db677 = True
    with state._heap.frame(state, (local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l619_1075a75d17_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l620_e3a4465859_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_89241435ea(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a(state, local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4a121d20a = True
    with state._heap.frame(state, (local_t2p_l675_4094721b58_0, local_t2p_l676_0cbaeab165_1, local_t2p_l677_94601467aa_2, local_t2p_l678_6c87c6a3ff_3, local_t2p_l679_59386d15de_4, local_t2p_l680_60d4bff0cf_5,)) as _roots:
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
                local_t2p_l681_68a5fc9c41_9 = value_9
                _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l682_ba80ab6d2f_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l683_80b808841d_17 = value_17
                _roots.scopes[-1].append(local_t2p_l683_80b808841d_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l684_6b13b4dad6_21 = value_21
                _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("tooBig")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l685_bed57af6b0_25 = value_25
                _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l681_68a5fc9c41_9
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l680_60d4bff0cf_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("value")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = local_t2p_l682_ba80ab6d2f_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l681_68a5fc9c41_9
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("length")
                _stmt_stack[-1].append(value_41)
                value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l683_80b808841d_17
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l681_68a5fc9c41_9
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_50)
                        value_52 = value_51
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = "string"
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_54, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l686_92366ffb5a_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            try:
                                value_62 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_62:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l686_92366ffb5a_60.get()
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                                    if value_65:
                                        def value_66():
                                            with _roots.heap.statement_context:
                                                value_67 = local_t2p_l682_ba80ab6d2f_13.get()
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = local_t2p_l676_0cbaeab165_1.get()
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell(value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell("length")
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell("Ge")
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_70, value_75, value_76)
                                                value_78 = value_77
                                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                                                _stmt_stack[-1].append(value_79)
                                                local_t2p_l686_92366ffb5a_60.value = value_79
                                        value_66()
                                    else:
                                        def value_80():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_80()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l686_92366ffb5a_60.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                    if value_83:
                                        def value_84():
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l682_ba80ab6d2f_13.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = local_t2p_l676_0cbaeab165_1.get()
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell("length")
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = 2.0
                                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_94,))
                                                _stmt_stack[-1].append(value_95)
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                value_97 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_93, value_96)
                                                _stmt_stack[-1].append(value_97)
                                                value_98 = _Cell(value_97)
                                                _stmt_stack[-1].append(value_98)
                                                value_99 = _Cell("Le")
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_88, value_98, value_99)
                                                value_101 = value_100
                                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                                _stmt_stack[-1].append(value_102)
                                                local_t2p_l686_92366ffb5a_60.value = value_102
                                        value_84()
                                    else:
                                        def value_103():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_103()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    value_104 = local_t2p_l686_92366ffb5a_60.get()
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                if value_107:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_110)
                            _stmt_stack[-1].append(value_111)
                            local_t2p_l687_bc56bf406b_111 = value_111
                            _roots.scopes[-1].append(local_t2p_l687_bc56bf406b_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_113 = local_t2p_l687_bc56bf406b_111
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = "codePointLength"
                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                            _stmt_stack[-1].append(value_118)
                            local_t2p_l688_493fa9e565_118 = value_118
                            _roots.scopes[-1].append(local_t2p_l688_493fa9e565_118)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_120 = local_t2p_l687_bc56bf406b_111
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = local_t2p_l688_493fa9e565_118
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                            _stmt_stack[-1].append(value_124)
                            local_t2p_l689_b1b645e8d3_124 = value_124
                            _roots.scopes[-1].append(local_t2p_l689_b1b645e8d3_124)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_126 = local_t2p_l689_b1b645e8d3_124
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l687_bc56bf406b_111
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l688_493fa9e565_118
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_132 = local_t2p_l681_68a5fc9c41_9
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _roots.keep(_Vector([value_135], 1))
                                local_t2p_l690_e5fb00f723_136 = _roots.bind(_Cell(value_136))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l690_e5fb00f723_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = value_141
                    value_108 = value_142
                else:
                    value_143 = local_t2p_l682_ba80ab6d2f_13.get()
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                    _stmt_stack[-1].append(value_145)
                    value_108 = value_145
                value_146 = _Cell(value_108)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = local_t2p_l683_80b808841d_17
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = local_t2p_l676_0cbaeab165_1.get()
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("length")
                _stmt_stack[-1].append(value_154)
                value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_151, value_156)
                value_158 = value_157
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_158,))
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                if value_161:
                    try:
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_162)
                        return value_162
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
                value_163 = local_t2p_l684_6b13b4dad6_21
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_165 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l691_23161ab220_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l691_23161ab220_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l691_23161ab220_167
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = "getLengthableOrigin"
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_170, value_173)
                        _stmt_stack[-1].append(value_174)
                        local_t2p_l692_134db50d7d_174 = value_174
                        _roots.scopes[-1].append(local_t2p_l692_134db50d7d_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l691_23161ab220_167
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = local_t2p_l692_134db50d7d_174
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_177, value_179)
                        _stmt_stack[-1].append(value_180)
                        local_t2p_l693_291882e2f9_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l693_291882e2f9_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = local_t2p_l693_291882e2f9_180
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = local_t2p_l691_23161ab220_167
                    value_185 = _Cell(value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = local_t2p_l692_134db50d7d_174
                    value_187 = _Cell(value_186)
                    _stmt_stack[-1].append(value_187)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_188 = local_t2p_l681_68a5fc9c41_9
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _roots.keep(_Vector([value_191], 1))
                            local_t2p_l694_4663863b8a_192 = _roots.bind(_Cell(value_192))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_194 = _roots.keep(local_t2p_l694_4663863b8a_192)
                        value_195 = value_194
                    value_196 = _Cell(value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_183, value_185, value_187, value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = value_197
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_164, value_199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_201 = local_t2p_l685_bed57af6b0_25
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l683_80b808841d_17
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = local_t2p_l676_0cbaeab165_1.get()
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("length")
                _stmt_stack[-1].append(value_209)
                value_210 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_208, value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell("Gt")
                _stmt_stack[-1].append(value_212)
                value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_206, value_211, value_212)
                value_214 = value_213
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_216)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_218 = local_t2p_l680_60d4bff0cf_5.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("issues")
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_219, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l695_c036deef79_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l695_c036deef79_221)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_223 = local_t2p_l695_c036deef79_221
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = "push"
                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_224, value_227)
                        _stmt_stack[-1].append(value_228)
                        local_t2p_l696_cdc11a75b6_228 = value_228
                        _roots.scopes[-1].append(local_t2p_l696_cdc11a75b6_228)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l695_c036deef79_221
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = local_t2p_l696_cdc11a75b6_228
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_231, value_233)
                        _stmt_stack[-1].append(value_234)
                        local_t2p_l697_7c5a81d2ed_234 = value_234
                        _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_234)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_236 = local_t2p_l697_7c5a81d2ed_234
                    value_237 = _Cell(value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = local_t2p_l695_c036deef79_221
                    value_239 = _Cell(value_238)
                    _stmt_stack[-1].append(value_239)
                    value_240 = local_t2p_l696_cdc11a75b6_228
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_242 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_242)
                                    local_t2p_l698_842daee19c_242 = value_242
                                    _roots.scopes[-1].append(local_t2p_l698_842daee19c_242)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_244 = local_t2p_l698_842daee19c_242
                                    value_245 = _Cell(value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell("origin")
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = local_t2p_l684_6b13b4dad6_21
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_245, value_246, value_250)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_252 = local_t2p_l698_842daee19c_242
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l685_bed57af6b0_25
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_257)
                                    if value_258:
                                        def value_260():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_261 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_261)
                                                    local_t2p_l699_7be156771c_261 = value_261
                                                    _roots.scopes[-1].append(local_t2p_l699_7be156771c_261)
                                                with _roots.heap.statement_context:
                                                    value_263 = local_t2p_l699_7be156771c_261
                                                    value_264 = _Cell(value_263)
                                                    _stmt_stack[-1].append(value_264)
                                                    value_265 = _Cell("code")
                                                    _stmt_stack[-1].append(value_265)
                                                    value_266 = "too_big"
                                                    value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_264, value_265, value_268)
                                                with _roots.heap.statement_context:
                                                    value_270 = local_t2p_l699_7be156771c_261
                                                    value_271 = _Cell(value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = _Cell("maximum")
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = local_t2p_l676_0cbaeab165_1.get()
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = _Cell("length")
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_274, value_275)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_271, value_272, value_277)
                                                value_279 = local_t2p_l699_7be156771c_261
                                                value_280 = value_279
                                            return value_280
                                        value_281 = _roots.keep(value_260())
                                        value_259 = value_281
                                    else:
                                        def value_282():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_283 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_283)
                                                    local_t2p_l700_7aaa304b72_283 = value_283
                                                    _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_283)
                                                with _roots.heap.statement_context:
                                                    value_285 = local_t2p_l700_7aaa304b72_283
                                                    value_286 = _Cell(value_285)
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell("code")
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = "too_small"
                                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                    _stmt_stack[-1].append(value_289)
                                                    value_290 = _Cell(value_289)
                                                    _stmt_stack[-1].append(value_290)
                                                    value_291 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_286, value_287, value_290)
                                                with _roots.heap.statement_context:
                                                    value_292 = local_t2p_l700_7aaa304b72_283
                                                    value_293 = _Cell(value_292)
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = _Cell("minimum")
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = local_t2p_l676_0cbaeab165_1.get()
                                                    _stmt_stack[-1].append(value_295)
                                                    value_296 = _Cell(value_295)
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = _Cell("length")
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_296, value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell(value_298)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_293, value_294, value_299)
                                                value_301 = local_t2p_l700_7aaa304b72_283
                                                value_302 = value_301
                                            return value_302
                                        value_303 = _roots.keep(value_282())
                                        value_259 = value_303
                                    value_304 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_253, value_304)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_306 = local_t2p_l698_842daee19c_242
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = _Cell("inclusive")
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = True
                                    value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_309,))
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_307, value_308, value_311)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_313 = local_t2p_l698_842daee19c_242
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell("exact")
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = True
                                    value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_316,))
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_314, value_315, value_318)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_320 = local_t2p_l698_842daee19c_242
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell("input")
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = local_t2p_l680_60d4bff0cf_5.get()
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = _Cell("value")
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_324, value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = _Cell(value_326)
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_321, value_322, value_327)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_329 = local_t2p_l698_842daee19c_242
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell("inst")
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = local_t2p_l675_4094721b58_0.get()
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = _Cell(value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_333)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_335 = local_t2p_l698_842daee19c_242
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell("continue")
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = local_t2p_l676_0cbaeab165_1.get()
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = _Cell("abort")
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_339, value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_342)
                                    value_344 = not (value_343)
                                    value_345 = value_344
                                    value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_345,))
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_336, value_337, value_347)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_349 = local_t2p_l698_842daee19c_242
                                value_350 = value_349
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _roots.keep(_Vector([value_351], 1))
                            local_t2p_l701_5f794eb7c4_352 = _roots.bind(_Cell(value_352))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_354 = _roots.keep(local_t2p_l701_5f794eb7c4_352)
                        value_355 = value_354
                    value_356 = _Cell(value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_237, value_239, value_241, value_356)
                    _stmt_stack[-1].append(value_357)
                    value_358 = value_357
            except (_Return, _Thrown) as _stmt_error:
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
                value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_359)
                return value_359
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc = False
def fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc(state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a890bdbc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l760_affd952862_0, local_t2p_l761_f1fa3d661f_1, local_t2p_l762_958dc011ef_2, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7(state, local_t2p_l964_7a71a6f838_0, local_t2p_l965_1be1a4cd78_1, local_t2p_l966_8e3c83d514_2, local_t2p_l967_d5ebaad8cd_3, local_t2p_l968_65a52202e9_4, local_t2p_l969_1e297a988f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c43b29e8e7 = True
    with state._heap.frame(state, (local_t2p_l964_7a71a6f838_0, local_t2p_l965_1be1a4cd78_1, local_t2p_l966_8e3c83d514_2, local_t2p_l967_d5ebaad8cd_3, local_t2p_l968_65a52202e9_4, local_t2p_l969_1e297a988f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l969_1e297a988f_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("value")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l970_28eefd140d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l970_28eefd140d_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l970_28eefd140d_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "endsWith"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l971_7d5ffef7e2_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l971_7d5ffef7e2_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l970_28eefd140d_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l971_7d5ffef7e2_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l972_aad8dd7193_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l972_aad8dd7193_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l972_aad8dd7193_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l970_28eefd140d_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l971_7d5ffef7e2_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l965_1be1a4cd78_1.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("suffix")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l973_88efa1536a_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l973_88efa1536a_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    try:
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_45)
                        return value_45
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
                        value_46 = local_t2p_l969_1e297a988f_5.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("issues")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l974_6c445a6902_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l974_6c445a6902_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l974_6c445a6902_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "push"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l975_343ca477a0_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l975_343ca477a0_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l974_6c445a6902_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l975_343ca477a0_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l976_f1addb610b_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l976_f1addb610b_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l976_f1addb610b_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l974_6c445a6902_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l975_343ca477a0_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_70 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l977_5ddcbbd744_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l977_5ddcbbd744_70
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("origin")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = "string"
                                    value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_73, value_74, value_77)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l977_5ddcbbd744_70
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("code")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = "invalid_format"
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_80, value_81, value_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l977_5ddcbbd744_70
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell("format")
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = "ends_with"
                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_87, value_88, value_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_93 = local_t2p_l977_5ddcbbd744_70
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell("suffix")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l965_1be1a4cd78_1.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("suffix")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_94, value_95, value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l977_5ddcbbd744_70
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell("input")
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = local_t2p_l969_1e297a988f_5.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell("value")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_106, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_103, value_104, value_109)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = local_t2p_l977_5ddcbbd744_70
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("inst")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l964_7a71a6f838_0.get()
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_112, value_113, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l977_5ddcbbd744_70
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("continue")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l965_1be1a4cd78_1.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("abort")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                                    value_126 = not (value_125)
                                    value_127 = value_126
                                    value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_127,))
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_129)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = local_t2p_l977_5ddcbbd744_70
                                value_132 = value_131
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _roots.keep(_Vector([value_133], 1))
                            local_t2p_l978_83591d0c96_134 = _roots.bind(_Cell(value_134))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_136 = _roots.keep(local_t2p_l978_83591d0c96_134)
                        value_137 = value_136
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = value_139
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_141)
                return value_141
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36cfaaea52 = True
    with state._heap.frame(state, (local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1068_9c6f4a6a20_1.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771(state, local_t2p_l1221_e72ebc42ad_0, local_t2p_l1222_94c6521933_1, local_t2p_l1223_4ef665522d_2, local_t2p_l1224_64b0c2da61_3, local_t2p_l1225_5f46dc2204_4, local_t2p_l1226_e7e65226d2_5, local_t2p_l1227_ef2c531b43_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771, unit_24be71d3a32a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26f5e90771 = True
    with state._heap.frame(state, (local_t2p_l1221_e72ebc42ad_0, local_t2p_l1222_94c6521933_1, local_t2p_l1223_4ef665522d_2, local_t2p_l1224_64b0c2da61_3, local_t2p_l1225_5f46dc2204_4, local_t2p_l1226_e7e65226d2_5, local_t2p_l1227_ef2c531b43_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1221_e72ebc42ad_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1222_94c6521933_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1223_4ef665522d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1227_ef2c531b43_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1224_64b0c2da61_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1225_5f46dc2204_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1227_ef2c531b43_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_1d734c1e75(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7b36406da2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_99231a9a88.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a79a26b409 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckSizeEquals")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a67f532f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCheckRegex")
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
