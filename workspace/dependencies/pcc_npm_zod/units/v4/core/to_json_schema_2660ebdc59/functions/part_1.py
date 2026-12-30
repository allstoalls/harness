# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1, unit_1cd8e40752bf, unit_232313f05355, unit_316a08267009, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e5ce1b0e2243, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_5 as unit_e5ce1b0e2243
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e6dc1d2e1 = True
    with state._heap.frame(state, (local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("allOf")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l442_981916214f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l442_981916214f_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("unions")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l443_7cdff1acde_11 = value_11
                _roots.scopes[-1].append(local_t2p_l443_7cdff1acde_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("folded")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l444_0c7325cf67_15 = value_15
                _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l442_981916214f_7
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l441_8510a59661_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("allOf")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_25 = _Cell("Array")
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(True)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l445_8af2c7bced_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l445_8af2c7bced_27
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = "isArray"
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l446_a340583acc_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l446_a340583acc_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_36 = local_t2p_l445_8af2c7bced_27
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = local_t2p_l446_a340583acc_34
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                                _stmt_stack[-1].append(value_40)
                                local_t2p_l447_55e12650b7_40 = value_40
                                _roots.scopes[-1].append(local_t2p_l447_55e12650b7_40)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_42 = local_t2p_l447_55e12650b7_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l445_8af2c7bced_27
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l446_a340583acc_34
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l442_981916214f_7
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l448_5962b1b3fa_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l448_5962b1b3fa_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                        value_61 = not (value_60)
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l449_a4336b834a_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l449_a4336b834a_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l449_a4336b834a_63
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                    if value_67:
                        value_69 = local_t2p_l449_a4336b834a_63
                        value_68 = value_69
                    else:
                        value_70 = local_t2p_l442_981916214f_7
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("length")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = 2.0
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_77,))
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell("Lt")
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_76, value_79, value_80)
                        value_82 = value_81
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_68 = value_83
                    value_84 = _roots.keep(value_68)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_87)
                        raise _Return(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = state.global____npm_cache_packages_e149b34141797f1bdf_bf4161540c.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("FOLDABLE_KEYS")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_89, value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l450_ac16e4845a_93 = _roots.bind(_Cell(value_93))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l450_ac16e4845a_93.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(0.0)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_96, value_97)
                        local_t2p_l451_be64301109_98 = value_98
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_102 = local_t2p_l451_be64301109_98
                                            value_103 = value_102 >= 0.0
                                            value_104 = value_103
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_104:
                                            break
                                        try:
                                            def value_105():
                                                nonlocal local_t2p_l451_be64301109_98
                                                _stmt_stack.append([])
                                                try:
                                                    value_106 = local_t2p_l450_ac16e4845a_93.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = local_t2p_l451_be64301109_98
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_107, value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_111)
                                                    local_t2p_l452_bb5b1c697e_112 = value_112
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_114 = local_t2p_l441_8510a59661_3.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = local_t2p_l452_bb5b1c697e_112
                                                    value_117 = value_116
                                                    value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_115, value_119)
                                                    value_121 = value_120
                                                    value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                                                    if value_124:
                                                        with _roots.heap.statement_context:
                                                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_125)
                                                            raise _Return(value_125)
                                                    else:
                                                        pass
                                            value_105()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_126():
                                                nonlocal local_t2p_l451_be64301109_98
                                                _stmt_stack.append([])
                                                try:
                                                    value_127 = local_t2p_l450_ac16e4845a_93.get()
                                                    _stmt_stack[-1].append(value_127)
                                                    value_128 = _Cell(value_127)
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = local_t2p_l451_be64301109_98
                                                    value_130 = value_129 + 1.0
                                                    value_131 = _Cell(value_130)
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_128, value_131)
                                                    local_t2p_l451_be64301109_98 = value_132
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_126()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_101:
                                if value_101.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l453_89415d9cf4_132 = _roots.bind(_Cell(value_101.value))
                                        with _roots.heap.statement_context:
                                            value_134 = None
                                            try:
                                                try:
                                                    def value_136():
                                                        nonlocal local_t2p_l451_be64301109_98
                                                        with _roots.heap.statement_context:
                                                            value_137 = local_t2p_l450_ac16e4845a_93.get()
                                                            _stmt_stack[-1].append(value_137)
                                                            value_138 = _Cell(value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_138)
                                                    value_136()
                                                except _Thrown as value_135:
                                                    if value_135.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l454_5c168e2a85_139 = _roots.bind(_Cell(value_135.value))
                                                    else:
                                                        raise
                                            except BaseException as value_135:
                                                value_134 = value_135
                                            if not isinstance(value_134, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_134):
                                                        pass
                                                except BaseException as value_135:
                                                    value_134 = value_135
                                            if value_134 is not None:
                                                raise value_134
                                        _stmt_stack.append([])
                                        try:
                                            value_141 = local_t2p_l453_89415d9cf4_132.get()
                                            _stmt_stack[-1].append(value_141)
                                            raise _Thrown("_exception_e18b50ad06c684", value_141, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_101:
                            value_100 = value_101
                        if not isinstance(value_100, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_100):
                                    _stmt_stack.append([])
                                    try:
                                        value_142 = local_t2p_l450_ac16e4845a_93.get()
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_143)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_101:
                                value_100 = value_101
                        if value_100 is not None:
                            raise value_100
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l443_7cdff1acde_11
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l442_981916214f_7
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l455_0676711305_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l455_0676711305_149)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l455_0676711305_149
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = "filter"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_152, value_155)
                        _stmt_stack[-1].append(value_156)
                        local_t2p_l456_b9221b7e47_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_156)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l455_0676711305_149
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = local_t2p_l456_b9221b7e47_156
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_159, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l457_5c93c63624_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l457_5c93c63624_162)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_164 = local_t2p_l457_5c93c63624_162
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l455_0676711305_149
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = local_t2p_l456_b9221b7e47_156
                    value_169 = _Cell(value_168)
                    _stmt_stack[-1].append(value_169)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_170 = _Cell("")
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(1.0)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell("(m) => UNION_KEYS.some((k) => Array.isArray(m[k]))")
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(False)
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(True)
                            _stmt_stack[-1].append(value_174)
                            def value_175():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_175()
                                return _Function(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5, invoke, clone, state._function_code(unit_e5ce1b0e2243.fn____npm_cache_packages_e149b34141797f1bdf_019a7112c5), (state, ))
                            value_176 = _roots.keep(value_175())
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_170, value_171, value_172, value_173, value_174, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = _roots.keep(_Vector([value_179], 1))
                            local_t2p_l458_738c2d6f83_180 = _roots.bind(_Cell(value_180))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_182 = _roots.keep(local_t2p_l458_738c2d6f83_180)
                        value_183 = value_182
                    value_184 = _Cell(value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_165, value_167, value_169, value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = value_185
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_187)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_189 = local_t2p_l444_0c7325cf67_15
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_192)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_194 = local_t2p_l443_7cdff1acde_11
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell("length")
                _stmt_stack[-1].append(value_198)
                value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                value_202 = not (value_201)
                value_203 = value_202
                value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_203,))
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                if value_206:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_207 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:13220")
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _Cell("foldObjects")
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell("function foldObjects(members) {\n    const objects = [];\n    for (const member of members) {\n        // A boolean subschema is legal JSON Schema and carries no keywords to fold.\n        if (typeof member !== \"object\" || member.type !== \"object\")\n            return null;\n        for (const key in member) {\n            if (!FOLDABLE_KEYS.has(key))\n                return null;\n        }\n        objects.push(member);\n    }\n    const properties = {};\n    const required = new Set();\n    for (const object of objects) {\n        for (const key in object.properties) {\n            // `in` would report a `__proto__` key as already present via the prototype chain and skip it.\n            if (Object.prototype.hasOwnProperty.call(properties, key))\n                continue;\n            // Every member constrains this key: the ones that declare it say how, and a `catchall` member constrains it too even though it does not name it. The key has to satisfy all of them, which is the same intersection one level down.\n            const parts = [];\n            for (const other of objects) {\n                const part = other.properties?.[key] ?? undeclaredConstraint(other);\n                if (part === null || part === undefined)\n                    continue;\n                if (!parts.some((seen) => JSON.stringify(seen) === JSON.stringify(part)))\n                    parts.push(part);\n            }\n            const merged = parts.length === 1\n                ? parts[0]\n                : (foldObjects(parts) ?? { allOf: parts });\n            assignProp(properties, key, merged);\n        }\n        for (const key of object.required ?? [])\n            required.add(key);\n    }\n    const folded = { type: \"object\", properties };\n    if (required.size)\n        folded.required = [...required];\n    // A key no member declares is rejected only when every member rejects it, so the fold is closed only when every member is. Otherwise it carries whatever the `catchall` members demand of such a key.\n    if (objects.every((object) => object.additionalProperties === false)) {\n        folded.additionalProperties = false;\n    }\n    else {\n        const constraints = [];\n        for (const object of objects) {\n            const constraint = undeclaredConstraint(object);\n            if (constraint && !constraints.some((seen) => JSON.stringify(seen) === JSON.stringify(constraint)))\n                constraints.push(constraint);\n        }\n        if (constraints.length === 1)\n            folded.additionalProperties = constraints[0];\n        else if (constraints.length > 1)\n            folded.additionalProperties = { allOf: constraints };\n    }\n    return folded;\n}")
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(True)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(True)
                                    _stmt_stack[-1].append(value_212)
                                    def value_213():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_213()
                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4e19576038), (state, ))
                                    value_214 = _roots.keep(value_213())
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_207, value_208, value_209, value_210, value_211, value_212, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_220 = local_t2p_l442_981916214f_7
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = _Cell(value_222)
                                            _stmt_stack[-1].append(value_223)
                                            value_224 = _roots.keep(_Vector([value_223], 1))
                                            local_t2p_l459_f025a8fe43_224 = _roots.bind(_Cell(value_224))
                                        value_226 = _roots.keep(local_t2p_l459_f025a8fe43_224)
                                        value_227 = value_226
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _Cell("foldObjects")
                                    _stmt_stack[-1].append(value_229)
                                    value_230 = _Cell(True)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_217, value_219, value_228, value_229, value_230)
                                    _stmt_stack[-1].append(value_231)
                                    local_t2p_l460_9b507ad7c4_231 = value_231
                                    _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_231)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_233 = local_t2p_l444_0c7325cf67_15
                                    value_234 = _Cell(value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = local_t2p_l460_9b507ad7c4_231
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_234, value_236)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_238 = local_t2p_l460_9b507ad7c4_231
                                value_239 = value_238
                            value_240 = _roots.keep(value_239)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_241 = _Cell("union")
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(False)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_241, value_242)
                            _stmt_stack[-1].append(value_243)
                            local_t2p_l461_2459c399db_243 = value_243
                            _roots.scopes[-1].append(local_t2p_l461_2459c399db_243)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_245 = _Cell("keyword")
                            _stmt_stack[-1].append(value_245)
                            value_246 = _Cell(False)
                            _stmt_stack[-1].append(value_246)
                            value_247 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_245, value_246)
                            _stmt_stack[-1].append(value_247)
                            local_t2p_l462_8dbc4a143e_247 = _roots.bind(_Cell(value_247))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_249 = _Cell("rest")
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(False)
                            _stmt_stack[-1].append(value_250)
                            value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_249, value_250)
                            _stmt_stack[-1].append(value_251)
                            local_t2p_l463_04970c883d_251 = value_251
                            _roots.scopes[-1].append(local_t2p_l463_04970c883d_251)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_253 = _Cell("branches")
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(False)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_253, value_254)
                            _stmt_stack[-1].append(value_255)
                            local_t2p_l464_06b95a23fa_255 = _roots.bind(_Cell(value_255))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_257 = local_t2p_l461_2459c399db_243
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = local_t2p_l443_7cdff1acde_11
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = 0.0
                            value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_263,))
                            _stmt_stack[-1].append(value_264)
                            value_265 = _Cell(value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_262, value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_258, value_267)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_269 = local_t2p_l462_8dbc4a143e_247.get()
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_271 = state.global____npm_cache_packages_e149b34141797f1bdf_5e81ec2984.get()
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell(value_271)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = _Cell("UNION_KEYS")
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_272, value_273)
                                    _stmt_stack[-1].append(value_274)
                                    local_t2p_l465_674f3ec0aa_274 = value_274
                                    _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_274)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_276 = local_t2p_l465_674f3ec0aa_274
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = "find"
                                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_277, value_280)
                                    _stmt_stack[-1].append(value_281)
                                    local_t2p_l466_b2a921a891_281 = value_281
                                    _roots.scopes[-1].append(local_t2p_l466_b2a921a891_281)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_283 = local_t2p_l465_674f3ec0aa_274
                                    value_284 = _Cell(value_283)
                                    _stmt_stack[-1].append(value_284)
                                    value_285 = local_t2p_l466_b2a921a891_281
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_284, value_286)
                                    _stmt_stack[-1].append(value_287)
                                    local_t2p_l467_77efe3b9a4_287 = value_287
                                    _roots.scopes[-1].append(local_t2p_l467_77efe3b9a4_287)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_289 = local_t2p_l467_77efe3b9a4_287
                                value_290 = _Cell(value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = local_t2p_l465_674f3ec0aa_274
                                value_292 = _Cell(value_291)
                                _stmt_stack[-1].append(value_292)
                                value_293 = local_t2p_l466_b2a921a891_281
                                value_294 = _Cell(value_293)
                                _stmt_stack[-1].append(value_294)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_295 = _Cell("")
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _Cell("(k) => Array.isArray(union[k])")
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = _Cell(False)
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = _Cell(True)
                                        _stmt_stack[-1].append(value_299)
                                        value_300 = local_t2p_l461_2459c399db_243
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        def value_302(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_303 = capture0.get()
                                                value_304 = _Cell(value_303)
                                                return value_302(value_304)
                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03), (state, capture0,))
                                        value_305 = _roots.keep(value_302(value_301))
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_295, value_296, value_297, value_298, value_299, value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _roots.keep(_Vector([value_308], 1))
                                        local_t2p_l468_2160f67ed6_309 = _roots.bind(_Cell(value_309))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_311 = _roots.keep(local_t2p_l468_2160f67ed6_309)
                                    value_312 = value_311
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_290, value_292, value_294, value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = value_314
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_270, value_316)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_318 = _Cell("Object")
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(True)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_318, value_319)
                                    _stmt_stack[-1].append(value_320)
                                    local_t2p_l469_aa49a37ac2_320 = value_320
                                    _roots.scopes[-1].append(local_t2p_l469_aa49a37ac2_320)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_322 = local_t2p_l469_aa49a37ac2_320
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = "keys"
                                    value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_323, value_326)
                                    _stmt_stack[-1].append(value_327)
                                    local_t2p_l470_0dc2b312c2_327 = value_327
                                    _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_327)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_329 = local_t2p_l469_aa49a37ac2_320
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = local_t2p_l470_0dc2b312c2_327
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_330, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    local_t2p_l471_c83676c4ec_333 = value_333
                                    _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_333)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_335 = local_t2p_l471_c83676c4ec_333
                                value_336 = _Cell(value_335)
                                _stmt_stack[-1].append(value_336)
                                value_337 = local_t2p_l469_aa49a37ac2_320
                                value_338 = _Cell(value_337)
                                _stmt_stack[-1].append(value_338)
                                value_339 = local_t2p_l470_0dc2b312c2_327
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_341 = local_t2p_l461_2459c399db_243
                                        value_342 = _Cell(value_341)
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = _Cell(value_343)
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _roots.keep(_Vector([value_344], 1))
                                        local_t2p_l472_0e053d156a_345 = _roots.bind(_Cell(value_345))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_347 = _roots.keep(local_t2p_l472_0e053d156a_345)
                                    value_348 = value_347
                                value_349 = _Cell(value_348)
                                _stmt_stack[-1].append(value_349)
                                value_350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_336, value_338, value_340, value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = value_350
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = _Cell("length")
                            _stmt_stack[-1].append(value_353)
                            value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = 1.0
                            value_357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_356,))
                            _stmt_stack[-1].append(value_357)
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_355, value_358)
                            value_360 = not (value_359)
                            value_361 = value_360
                            value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_361,))
                            _stmt_stack[-1].append(value_362)
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_363)
                            if value_364:
                                _stmt_stack.append([])
                                try:
                                    value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_365)
                                    raise _Return(value_365)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_366 = local_t2p_l463_04970c883d_251
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_368 = local_t2p_l442_981916214f_7
                                    value_369 = _Cell(value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                    _stmt_stack[-1].append(value_370)
                                    local_t2p_l473_c953517ffb_370 = value_370
                                    _roots.scopes[-1].append(local_t2p_l473_c953517ffb_370)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l473_c953517ffb_370
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = "filter"
                                    value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = _Cell(value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_373, value_376)
                                    _stmt_stack[-1].append(value_377)
                                    local_t2p_l474_1c07885d0b_377 = value_377
                                    _roots.scopes[-1].append(local_t2p_l474_1c07885d0b_377)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_379 = local_t2p_l473_c953517ffb_370
                                    value_380 = _Cell(value_379)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = local_t2p_l474_1c07885d0b_377
                                    value_382 = _Cell(value_381)
                                    _stmt_stack[-1].append(value_382)
                                    value_383 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_380, value_382)
                                    _stmt_stack[-1].append(value_383)
                                    local_t2p_l475_7e914a0058_383 = value_383
                                    _roots.scopes[-1].append(local_t2p_l475_7e914a0058_383)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_385 = local_t2p_l475_7e914a0058_383
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = local_t2p_l473_c953517ffb_370
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                value_389 = local_t2p_l474_1c07885d0b_377
                                value_390 = _Cell(value_389)
                                _stmt_stack[-1].append(value_390)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_391 = _Cell("")
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell("(m) => m !== union")
                                        _stmt_stack[-1].append(value_393)
                                        value_394 = _Cell(False)
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _Cell(True)
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = local_t2p_l461_2459c399db_243
                                        value_397 = _Cell(value_396)
                                        _stmt_stack[-1].append(value_397)
                                        def value_398(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_399 = capture0.get()
                                                value_400 = _Cell(value_399)
                                                return value_398(value_400)
                                            return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_67909b23bb), (state, capture0,))
                                        value_401 = _roots.keep(value_398(value_397))
                                        value_402 = _Cell(value_401)
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_391, value_392, value_393, value_394, value_395, value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = _Cell(value_403)
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = _roots.keep(_Vector([value_404], 1))
                                        local_t2p_l476_ffeb3cef7b_405 = _roots.bind(_Cell(value_405))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_407 = _roots.keep(local_t2p_l476_ffeb3cef7b_405)
                                    value_408 = value_407
                                value_409 = _Cell(value_408)
                                _stmt_stack[-1].append(value_409)
                                value_410 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_386, value_388, value_390, value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = value_410
                            value_412 = _Cell(value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_367, value_412)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_414 = local_t2p_l464_06b95a23fa_255.get()
                            _stmt_stack[-1].append(value_414)
                            value_415 = _Cell(value_414)
                            _stmt_stack[-1].append(value_415)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_416 = local_t2p_l461_2459c399db_243
                                    value_417 = _Cell(value_416)
                                    _stmt_stack[-1].append(value_417)
                                    value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                    _stmt_stack[-1].append(value_418)
                                    value_419 = _Cell(value_418)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = local_t2p_l462_8dbc4a143e_247.get()
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = _Cell(value_420)
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_419, value_423)
                                    _stmt_stack[-1].append(value_424)
                                    local_t2p_l477_c38470c0d3_424 = value_424
                                    _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_424)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_426 = local_t2p_l477_c38470c0d3_424
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = "map"
                                    value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = _Cell(value_429)
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_427, value_430)
                                    _stmt_stack[-1].append(value_431)
                                    local_t2p_l478_ae37251f97_431 = value_431
                                    _roots.scopes[-1].append(local_t2p_l478_ae37251f97_431)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_433 = local_t2p_l477_c38470c0d3_424
                                    value_434 = _Cell(value_433)
                                    _stmt_stack[-1].append(value_434)
                                    value_435 = local_t2p_l478_ae37251f97_431
                                    value_436 = _Cell(value_435)
                                    _stmt_stack[-1].append(value_436)
                                    value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_434, value_436)
                                    _stmt_stack[-1].append(value_437)
                                    local_t2p_l479_05409d6a8c_437 = value_437
                                    _roots.scopes[-1].append(local_t2p_l479_05409d6a8c_437)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_439 = local_t2p_l479_05409d6a8c_437
                                value_440 = _Cell(value_439)
                                _stmt_stack[-1].append(value_440)
                                value_441 = local_t2p_l477_c38470c0d3_424
                                value_442 = _Cell(value_441)
                                _stmt_stack[-1].append(value_442)
                                value_443 = local_t2p_l478_ae37251f97_431
                                value_444 = _Cell(value_443)
                                _stmt_stack[-1].append(value_444)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_445 = _Cell("")
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_446)
                                        value_447 = _Cell("(branch) => foldObjects([...rest, branch])")
                                        _stmt_stack[-1].append(value_447)
                                        value_448 = _Cell(False)
                                        _stmt_stack[-1].append(value_448)
                                        value_449 = _Cell(True)
                                        _stmt_stack[-1].append(value_449)
                                        value_450 = local_t2p_l463_04970c883d_251
                                        value_451 = _Cell(value_450)
                                        _stmt_stack[-1].append(value_451)
                                        def value_452(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_453 = capture0.get()
                                                value_454 = _Cell(value_453)
                                                return value_452(value_454)
                                            return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ed25a5cb6b), (state, capture0,))
                                        value_455 = _roots.keep(value_452(value_451))
                                        value_456 = _Cell(value_455)
                                        _stmt_stack[-1].append(value_456)
                                        value_457 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_445, value_446, value_447, value_448, value_449, value_456)
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = _Cell(value_457)
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = _roots.keep(_Vector([value_458], 1))
                                        local_t2p_l480_3616a0eccc_459 = _roots.bind(_Cell(value_459))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_461 = _roots.keep(local_t2p_l480_3616a0eccc_459)
                                    value_462 = value_461
                                value_463 = _Cell(value_462)
                                _stmt_stack[-1].append(value_463)
                                value_464 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_440, value_442, value_444, value_463)
                                _stmt_stack[-1].append(value_464)
                                value_465 = value_464
                            value_466 = _Cell(value_465)
                            _stmt_stack[-1].append(value_466)
                            value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_415, value_466)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_468 = local_t2p_l464_06b95a23fa_255.get()
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell(value_468)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_469)
                                    _stmt_stack[-1].append(value_470)
                                    local_t2p_l481_b96326ab50_470 = value_470
                                    _roots.scopes[-1].append(local_t2p_l481_b96326ab50_470)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_472 = local_t2p_l481_b96326ab50_470
                                    value_473 = _Cell(value_472)
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = "some"
                                    value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
                                    _stmt_stack[-1].append(value_475)
                                    value_476 = _Cell(value_475)
                                    _stmt_stack[-1].append(value_476)
                                    value_477 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_473, value_476)
                                    _stmt_stack[-1].append(value_477)
                                    local_t2p_l482_951451dd01_477 = value_477
                                    _roots.scopes[-1].append(local_t2p_l482_951451dd01_477)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_479 = local_t2p_l481_b96326ab50_470
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = local_t2p_l482_951451dd01_477
                                    value_482 = _Cell(value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_480, value_482)
                                    _stmt_stack[-1].append(value_483)
                                    local_t2p_l483_22f2ebc3d5_483 = value_483
                                    _roots.scopes[-1].append(local_t2p_l483_22f2ebc3d5_483)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_485 = local_t2p_l483_22f2ebc3d5_483
                                value_486 = _Cell(value_485)
                                _stmt_stack[-1].append(value_486)
                                value_487 = local_t2p_l481_b96326ab50_470
                                value_488 = _Cell(value_487)
                                _stmt_stack[-1].append(value_488)
                                value_489 = local_t2p_l482_951451dd01_477
                                value_490 = _Cell(value_489)
                                _stmt_stack[-1].append(value_490)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_491 = _Cell("")
                                        _stmt_stack[-1].append(value_491)
                                        value_492 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_492)
                                        value_493 = _Cell("(b) => !b")
                                        _stmt_stack[-1].append(value_493)
                                        value_494 = _Cell(False)
                                        _stmt_stack[-1].append(value_494)
                                        value_495 = _Cell(True)
                                        _stmt_stack[-1].append(value_495)
                                        def value_496():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_496()
                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9), (state, ))
                                        value_497 = _roots.keep(value_496())
                                        value_498 = _Cell(value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_491, value_492, value_493, value_494, value_495, value_498)
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = _Cell(value_499)
                                        _stmt_stack[-1].append(value_500)
                                        value_501 = _roots.keep(_Vector([value_500], 1))
                                        local_t2p_l484_6f79ce13b2_501 = _roots.bind(_Cell(value_501))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_503 = _roots.keep(local_t2p_l484_6f79ce13b2_501)
                                    value_504 = value_503
                                value_505 = _Cell(value_504)
                                _stmt_stack[-1].append(value_505)
                                value_506 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_486, value_488, value_490, value_505)
                                _stmt_stack[-1].append(value_506)
                                value_507 = value_506
                            value_508 = _Cell(value_507)
                            _stmt_stack[-1].append(value_508)
                            value_509 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_508)
                            if value_509:
                                _stmt_stack.append([])
                                try:
                                    value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_510)
                                    raise _Return(value_510)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_511():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_512 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_512)
                                                    local_t2p_l485_5c45851d91_512 = value_512
                                                    _roots.scopes[-1].append(local_t2p_l485_5c45851d91_512)
                                                with _roots.heap.statement_context:
                                                    value_514 = local_t2p_l485_5c45851d91_512
                                                    value_515 = _Cell(value_514)
                                                    _stmt_stack[-1].append(value_515)
                                                    value_516 = local_t2p_l462_8dbc4a143e_247.get()
                                                    _stmt_stack[-1].append(value_516)
                                                    value_517 = _Cell(value_516)
                                                    _stmt_stack[-1].append(value_517)
                                                    value_518 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_517)
                                                    _stmt_stack[-1].append(value_518)
                                                    value_519 = _Cell(value_518)
                                                    _stmt_stack[-1].append(value_519)
                                                    value_520 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_519)
                                                    _stmt_stack[-1].append(value_520)
                                                    value_521 = _Cell(value_520)
                                                    _stmt_stack[-1].append(value_521)
                                                    value_522 = local_t2p_l464_06b95a23fa_255.get()
                                                    _stmt_stack[-1].append(value_522)
                                                    value_523 = _Cell(value_522)
                                                    _stmt_stack[-1].append(value_523)
                                                    value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523)
                                                    _stmt_stack[-1].append(value_524)
                                                    value_525 = _Cell(value_524)
                                                    _stmt_stack[-1].append(value_525)
                                                    value_526 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_515, value_521, value_525)
                                                value_527 = local_t2p_l485_5c45851d91_512
                                                value_528 = value_527
                                            return value_528
                                        value_529 = _roots.keep(value_511())
                                        local_t2p_l486_cac44bebe9_529 = value_529
                                        _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_529)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_531 = local_t2p_l444_0c7325cf67_15
                                        value_532 = _Cell(value_531)
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = local_t2p_l486_cac44bebe9_529
                                        value_534 = _Cell(value_533)
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_532, value_534)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_536 = local_t2p_l486_cac44bebe9_529
                                    value_537 = value_536
                                value_538 = _roots.keep(value_537)
                        except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_539 = local_t2p_l444_0c7325cf67_15
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_540)
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(value_541)
                _stmt_stack[-1].append(value_542)
                value_543 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_542)
                value_544 = not (value_543)
                value_545 = value_544
                value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_545,))
                _stmt_stack[-1].append(value_546)
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_547)
                if value_548:
                    _stmt_stack.append([])
                    try:
                        value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_549)
                        raise _Return(value_549)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_550 = local_t2p_l441_8510a59661_3.get()
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                value_552 = "allOf"
                value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(value_553)
                _stmt_stack[-1].append(value_554)
                value_555 = _Cell(True)
                _stmt_stack[-1].append(value_555)
                value_556 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_551, value_554, value_555)
                value_557 = value_556
                value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_557,))
                _stmt_stack[-1].append(value_558)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_559 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99")
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell("assignProps")
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(1.0)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell("function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}")
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(True)
                _stmt_stack[-1].append(value_563)
                value_564 = _Cell(True)
                _stmt_stack[-1].append(value_564)
                def value_565():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_565()
                    return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                value_566 = _roots.keep(value_565())
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_559, value_560, value_561, value_562, value_563, value_564, value_567)
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_572 = local_t2p_l441_8510a59661_3.get()
                        _stmt_stack[-1].append(value_572)
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = local_t2p_l444_0c7325cf67_15
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = _roots.keep(_Vector([value_573, value_577], 2))
                        local_t2p_l487_b0a398fc1c_578 = _roots.bind(_Cell(value_578))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_580 = _roots.keep(local_t2p_l487_b0a398fc1c_578)
                    value_581 = value_580
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = _Cell("assignProps")
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell(True)
                _stmt_stack[-1].append(value_584)
                value_585 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_569, value_571, value_582, value_583, value_584)
                _stmt_stack[-1].append(value_585)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_586)
                raise _Return(value_586)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57(state, local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3, local_t2p_l844_629c53ca5e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57, unit_8c3c7782337c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_4 as unit_8c3c7782337c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b701f33b57 = True
    with state._heap.frame(state, (local_t2p_l840_306f836722_0, local_t2p_l841_64d3f155f0_1, local_t2p_l842_6642327029_2, local_t2p_l843_fa5e63dcb0_3, local_t2p_l844_629c53ca5e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l840_306f836722_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l844_629c53ca5e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l841_64d3f155f0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l842_6642327029_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l844_629c53ca5e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8c3c7782337c.fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e19576038"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, unit_42743286b416, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e19576038 = True
    with state._heap.frame(state, (local_t2p_l871_93477ab4a2_0, local_t2p_l872_b37558516d_1, local_t2p_l873_0f0d041dcc_2, local_t2p_l874_6b05b47c9c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l872_b37558516d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l874_6b05b47c9c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l871_93477ab4a2_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l874_6b05b47c9c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_38028331e4(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8(state, local_t2p_l915_8f4ac80bf9_0, local_t2p_l916_39a91f0ae6_1, local_t2p_l917_2f1829726b_2, local_t2p_l918_0317907e44_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8, unit_1cd8e40752bf, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_af36d2e1ca4c, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_9 as unit_af36d2e1ca4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f70919dc8 = True
    with state._heap.frame(state, (local_t2p_l915_8f4ac80bf9_0, local_t2p_l916_39a91f0ae6_1, local_t2p_l917_2f1829726b_2, local_t2p_l918_0317907e44_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_5e81ec2984.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("UNION_KEYS")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l919_656cf0cafa_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l919_656cf0cafa_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l919_656cf0cafa_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "some"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l920_69fd72e8f7_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l920_69fd72e8f7_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l919_656cf0cafa_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l920_69fd72e8f7_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l921_7b8cf40a5a_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l921_7b8cf40a5a_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l921_7b8cf40a5a_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l919_656cf0cafa_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l920_69fd72e8f7_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = _Cell("")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(1.0)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell("(k) => Array.isArray(m[k])")
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(False)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l918_0317907e44_3.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            def value_36(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_37 = capture0.get()
                                    value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                                    value_39 = _Cell(value_38)
                                    return value_36(value_39)
                                return _Function(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3, invoke, clone, state._function_code(unit_af36d2e1ca4c.fn____npm_cache_packages_e149b34141797f1bdf_c25e049cb3), (state, capture0,))
                            value_40 = _roots.keep(value_36(value_35))
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _roots.keep(_Vector([value_43], 1))
                            local_t2p_l922_ec6882db8b_44 = _roots.bind(_Cell(value_44))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l922_ec6882db8b_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                _roots.operands[0].append(value_50)
                return value_50
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03 = False
def fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03(state, local_t2p_l936_06c9f58fca_0, local_t2p_l937_05a72c8605_1, local_t2p_l938_4acf75f896_2, local_t2p_l939_cbe7f05893_3, local_t2p_l940_d44095e315_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03, unit_c5fed1039dd5, unit_d9bfb981a530
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_291a5f7d03 = True
    with state._heap.frame(state, (local_t2p_l936_06c9f58fca_0, local_t2p_l937_05a72c8605_1, local_t2p_l938_4acf75f896_2, local_t2p_l939_cbe7f05893_3, local_t2p_l940_d44095e315_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l936_06c9f58fca_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l940_d44095e315_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l937_05a72c8605_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l938_4acf75f896_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l940_d44095e315_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_77e84b3490(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9(state, local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2, local_t2p_l970_28eefd140d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9, unit_c5fed1039dd5, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02eda9aad9 = True
    with state._heap.frame(state, (local_t2p_l967_d5ebaad8cd_0, local_t2p_l968_65a52202e9_1, local_t2p_l969_1e297a988f_2, local_t2p_l970_28eefd140d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l970_28eefd140d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l967_d5ebaad8cd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l968_65a52202e9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l970_28eefd140d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac(state, local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac, unit_c5fed1039dd5, unit_d33207cfb7ea
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_b as unit_d33207cfb7ea
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18076d31ac = True
    with state._heap.frame(state, (local_t2p_l1149_9821e3a5c3_0, local_t2p_l1150_5c304d2740_1, local_t2p_l1151_df4acaaa09_2, local_t2p_l1152_98e9b8f484_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1149_9821e3a5c3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1150_5c304d2740_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1152_98e9b8f484_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d33207cfb7ea.fn____npm_cache_packages_e149b34141797f1bdf_864b58facf(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca = False
def fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca, unit_42743286b416, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_79d6a80cca = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2, unit_1cd8e40752bf, unit_46b05f7d8c25, unit_5f1acd6a945c, unit_b4498f1e517c, unit_d9bfb981a530, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_e as unit_46b05f7d8c25
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7b53914f2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41(state)
                    def clone():
                        return value_3()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_9724fd2f41), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8(state)
                    def clone():
                        return value_6()
                    return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ba627f5ef8), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c(state)
                    def clone():
                        return value_12()
                    return _Function(unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c, invoke, clone, state._function_code(unit_46b05f7d8c25.fn____npm_cache_packages_e149b34141797f1bdf_6f65aafc3c), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266(state)
                    def clone():
                        return value_15()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_46700a2266), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_42638101ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42638101ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42638101ce = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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
