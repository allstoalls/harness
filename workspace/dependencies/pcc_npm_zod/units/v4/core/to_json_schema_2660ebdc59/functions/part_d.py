# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38028331e4(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38028331e4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4, unit_1cd8e40752bf, unit_232313f05355, unit_27fa1200fdb8, unit_316a08267009, unit_32323df03657, unit_3a82fba7b74a, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_1 as unit_3a82fba7b74a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38028331e4 = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("objects")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l329_66e44cccec_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("properties")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l330_a7a556d2e6_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("required")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l331_04a0b96ad3_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("folded")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l332_2e8e5cea2c_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l329_66e44cccec_7.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = _Vector([], 0)
                        local_t2p_l333_c4a0bbdee7_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l333_c4a0bbdee7_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_29)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_31 = local_t2p_l328_670452ffce_3.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l334_b526001ead_33 = _roots.bind(_Cell(value_33))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l334_b526001ead_33.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(0.0)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_36, value_37)
                        local_t2p_l335_a902c26e78_38 = value_38
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_40 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_42 = local_t2p_l335_a902c26e78_38
                                            value_43 = value_42 >= 0.0
                                            value_44 = value_43
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_44:
                                            break
                                        try:
                                            def value_45():
                                                nonlocal local_t2p_l335_a902c26e78_38
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_46 = local_t2p_l334_b526001ead_33.get()
                                                        _stmt_stack[-1].append(value_46)
                                                        value_47 = _Cell(value_46)
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = local_t2p_l335_a902c26e78_38
                                                        value_49 = _Cell(value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_47, value_49)
                                                        _stmt_stack[-1].append(value_50)
                                                        local_t2p_l336_38fbb941ca_50 = value_50
                                                        _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_50)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_52 = local_t2p_l336_38fbb941ca_50
                                                                value_53 = _Cell(value_52)
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_53)
                                                                value_55 = value_54
                                                                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = "object"
                                                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                                                _stmt_stack[-1].append(value_59)
                                                                value_60 = _Cell(value_59)
                                                                _stmt_stack[-1].append(value_60)
                                                                value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_57, value_60)
                                                                value_62 = not (value_61)
                                                                value_63 = value_62
                                                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                                                                _stmt_stack[-1].append(value_64)
                                                                local_t2p_l337_e2a8cb9c5b_64 = value_64
                                                                _roots.scopes[-1].append(local_t2p_l337_e2a8cb9c5b_64)
                                                            value_66 = local_t2p_l337_e2a8cb9c5b_64
                                                            value_67 = _Cell(value_66)
                                                            _stmt_stack[-1].append(value_67)
                                                            value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                                                            if value_68:
                                                                value_70 = local_t2p_l337_e2a8cb9c5b_64
                                                                value_69 = value_70
                                                            else:
                                                                value_71 = local_t2p_l336_38fbb941ca_50
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell("type")
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = _Cell(value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = "object"
                                                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                                _stmt_stack[-1].append(value_77)
                                                                value_78 = _Cell(value_77)
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_78)
                                                                value_80 = not (value_79)
                                                                value_81 = value_80
                                                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_81,))
                                                                _stmt_stack[-1].append(value_82)
                                                                value_69 = value_82
                                                            value_83 = _roots.keep(value_69)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                                                        if value_85:
                                                            with _roots.heap.statement_context:
                                                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                _stmt_stack[-1].append(value_86)
                                                                raise _Return(value_86)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_87 = _Cell("key")
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = _Cell(False)
                                                                _stmt_stack[-1].append(value_88)
                                                                value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_87, value_88)
                                                                _stmt_stack[-1].append(value_89)
                                                                local_t2p_l338_73e917c1d2_89 = value_89
                                                                _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_89)
                                                            with _roots.heap.statement_context:
                                                                value_91 = local_t2p_l336_38fbb941ca_50
                                                                value_92 = _Cell(value_91)
                                                                _stmt_stack[-1].append(value_92)
                                                                value_93 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_92)
                                                                _stmt_stack[-1].append(value_93)
                                                                local_t2p_l339_697156627f_93 = value_93
                                                                _roots.scopes[-1].append(local_t2p_l339_697156627f_93)
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    with _roots.heap.statement_context:
                                                                        value_95 = local_t2p_l339_697156627f_93
                                                                        value_96 = _Cell(value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_96)
                                                                        value_98 = value_97
                                                                    if not value_98:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_99 = _Cell("key")
                                                                                _stmt_stack[-1].append(value_99)
                                                                                value_100 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_100)
                                                                                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_99, value_100)
                                                                                _stmt_stack[-1].append(value_101)
                                                                                local_t2p_l340_8671252379_101 = value_101
                                                                                _roots.scopes[-1].append(local_t2p_l340_8671252379_101)
                                                                            with _roots.heap.statement_context:
                                                                                value_103 = local_t2p_l340_8671252379_101
                                                                                value_104 = _Cell(value_103)
                                                                                _stmt_stack[-1].append(value_104)
                                                                                value_105 = local_t2p_l339_697156627f_93
                                                                                value_106 = _Cell(value_105)
                                                                                _stmt_stack[-1].append(value_106)
                                                                                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_106)
                                                                                _stmt_stack[-1].append(value_107)
                                                                                value_108 = _Cell(value_107)
                                                                                _stmt_stack[-1].append(value_108)
                                                                                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_108)
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_110 = state.global____npm_cache_packages_e149b34141797f1bdf_bf4161540c.get()
                                                                                        _stmt_stack[-1].append(value_110)
                                                                                        value_111 = _Cell(value_110)
                                                                                        _stmt_stack[-1].append(value_111)
                                                                                        value_112 = _Cell("FOLDABLE_KEYS")
                                                                                        _stmt_stack[-1].append(value_112)
                                                                                        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_111, value_112)
                                                                                        _stmt_stack[-1].append(value_113)
                                                                                        local_t2p_l341_e05c5baa67_113 = value_113
                                                                                        _roots.scopes[-1].append(local_t2p_l341_e05c5baa67_113)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_115 = local_t2p_l341_e05c5baa67_113
                                                                                        value_116 = _Cell(value_115)
                                                                                        _stmt_stack[-1].append(value_116)
                                                                                        value_117 = "has"
                                                                                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                                                                        _stmt_stack[-1].append(value_118)
                                                                                        value_119 = _Cell(value_118)
                                                                                        _stmt_stack[-1].append(value_119)
                                                                                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                                                                                        _stmt_stack[-1].append(value_120)
                                                                                        local_t2p_l342_b343c6b969_120 = value_120
                                                                                        _roots.scopes[-1].append(local_t2p_l342_b343c6b969_120)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_122 = local_t2p_l341_e05c5baa67_113
                                                                                        value_123 = _Cell(value_122)
                                                                                        _stmt_stack[-1].append(value_123)
                                                                                        value_124 = local_t2p_l342_b343c6b969_120
                                                                                        value_125 = _Cell(value_124)
                                                                                        _stmt_stack[-1].append(value_125)
                                                                                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                                                                                        _stmt_stack[-1].append(value_126)
                                                                                        local_t2p_l343_a5205c3b57_126 = value_126
                                                                                        _roots.scopes[-1].append(local_t2p_l343_a5205c3b57_126)
                                                                                    value_128 = local_t2p_l343_a5205c3b57_126
                                                                                    value_129 = _Cell(value_128)
                                                                                    _stmt_stack[-1].append(value_129)
                                                                                    value_130 = local_t2p_l341_e05c5baa67_113
                                                                                    value_131 = _Cell(value_130)
                                                                                    _stmt_stack[-1].append(value_131)
                                                                                    value_132 = local_t2p_l342_b343c6b969_120
                                                                                    value_133 = _Cell(value_132)
                                                                                    _stmt_stack[-1].append(value_133)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_134 = local_t2p_l340_8671252379_101
                                                                                            value_135 = _Cell(value_134)
                                                                                            _stmt_stack[-1].append(value_135)
                                                                                            value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                                                                            _stmt_stack[-1].append(value_136)
                                                                                            value_137 = _Cell(value_136)
                                                                                            _stmt_stack[-1].append(value_137)
                                                                                            value_138 = _roots.keep(_Vector([value_137], 1))
                                                                                            local_t2p_l344_14dfc5db96_138 = _roots.bind(_Cell(value_138))
                                                                                        value_140 = _roots.keep(local_t2p_l344_14dfc5db96_138)
                                                                                        value_141 = value_140
                                                                                    value_142 = _Cell(value_141)
                                                                                    _stmt_stack[-1].append(value_142)
                                                                                    value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_142)
                                                                                    _stmt_stack[-1].append(value_143)
                                                                                    value_144 = value_143
                                                                                value_145 = _Cell(value_144)
                                                                                _stmt_stack[-1].append(value_145)
                                                                                value_146 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_145)
                                                                                value_147 = not (value_146)
                                                                                value_148 = value_147
                                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_148,))
                                                                                _stmt_stack[-1].append(value_149)
                                                                                value_150 = _Cell(value_149)
                                                                                _stmt_stack[-1].append(value_150)
                                                                                value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_150)
                                                                                if value_151:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                        _stmt_stack[-1].append(value_152)
                                                                                        raise _Return(value_152)
                                                                                else:
                                                                                    pass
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
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_153 = local_t2p_l329_66e44cccec_7.get()
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                local_t2p_l345_3f7dd99a61_155 = value_155
                                                                _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_155)
                                                            with _roots.heap.statement_context:
                                                                value_157 = local_t2p_l345_3f7dd99a61_155
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = "push"
                                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = _Cell(value_160)
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                local_t2p_l346_6915abd1f2_162 = value_162
                                                                _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_162)
                                                            with _roots.heap.statement_context:
                                                                value_164 = local_t2p_l345_3f7dd99a61_155
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = local_t2p_l346_6915abd1f2_162
                                                                value_167 = _Cell(value_166)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                local_t2p_l347_8684e3be51_168 = value_168
                                                                _roots.scopes[-1].append(local_t2p_l347_8684e3be51_168)
                                                            value_170 = local_t2p_l347_8684e3be51_168
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l345_3f7dd99a61_155
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = local_t2p_l346_6915abd1f2_162
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_176 = local_t2p_l336_38fbb941ca_50
                                                                    value_177 = _Cell(value_176)
                                                                    value_178 = _Vector([value_177], 1)
                                                                    local_t2p_l348_5ae7dcd2e8_178 = _roots.bind(_Cell(value_178))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_180 = _roots.keep(local_t2p_l348_5ae7dcd2e8_178)
                                                                value_181 = value_180
                                                            value_182 = _Cell(value_181)
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_182)
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = value_183
                                            value_45()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_185():
                                                nonlocal local_t2p_l335_a902c26e78_38
                                                _stmt_stack.append([])
                                                try:
                                                    value_186 = local_t2p_l334_b526001ead_33.get()
                                                    _stmt_stack[-1].append(value_186)
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = local_t2p_l335_a902c26e78_38
                                                    value_189 = value_188 + 1.0
                                                    value_190 = _Cell(value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_187, value_190)
                                                    local_t2p_l335_a902c26e78_38 = value_191
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_185()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_41:
                                if value_41.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l349_5e2d6d5316_191 = _roots.bind(_Cell(value_41.value))
                                        with _roots.heap.statement_context:
                                            value_193 = None
                                            try:
                                                try:
                                                    def value_195():
                                                        nonlocal local_t2p_l335_a902c26e78_38
                                                        with _roots.heap.statement_context:
                                                            value_196 = local_t2p_l334_b526001ead_33.get()
                                                            _stmt_stack[-1].append(value_196)
                                                            value_197 = _Cell(value_196)
                                                            _stmt_stack[-1].append(value_197)
                                                            value_198 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_197)
                                                    value_195()
                                                except _Thrown as value_194:
                                                    if value_194.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l350_8dda48208b_198 = _roots.bind(_Cell(value_194.value))
                                                    else:
                                                        raise
                                            except BaseException as value_194:
                                                value_193 = value_194
                                            if not isinstance(value_193, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_193):
                                                        pass
                                                except BaseException as value_194:
                                                    value_193 = value_194
                                            if value_193 is not None:
                                                raise value_193
                                        _stmt_stack.append([])
                                        try:
                                            value_200 = local_t2p_l349_5e2d6d5316_191.get()
                                            _stmt_stack[-1].append(value_200)
                                            raise _Thrown("_exception_e18b50ad06c684", value_200, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_41:
                            value_40 = value_41
                        if not isinstance(value_40, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_40):
                                    _stmt_stack.append([])
                                    try:
                                        value_201 = local_t2p_l334_b526001ead_33.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_202)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_41:
                                value_40 = value_41
                        if value_40 is not None:
                            raise value_40
            _stmt_stack.append([])
            try:
                value_204 = local_t2p_l330_a7a556d2e6_11.get()
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_206 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_206)
                        local_t2p_l351_b2d5fd1391_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_206)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_208 = local_t2p_l351_b2d5fd1391_206
                    value_209 = value_208
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_205, value_210)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_212 = local_t2p_l331_04a0b96ad3_15.get()
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell(value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell("Set")
                _stmt_stack[-1].append(value_214)
                value_215 = _Cell(True)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_214, value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                with _roots.heap.scope_context:
                    try:
                        value_218 = _Vector([], 0)
                        local_t2p_l352_a99d0414e6_218 = _roots.bind(_Cell(value_218))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_220 = _roots.keep(local_t2p_l352_a99d0414e6_218)
                    value_221 = value_220
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_217, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_213, value_224)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_226 = local_t2p_l329_66e44cccec_7.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l353_e7ab0aad91_230 = _roots.bind(_Cell(value_230))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l353_e7ab0aad91_230.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(0.0)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_233, value_234)
                        local_t2p_l354_3cc7795cc5_235 = value_235
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_237 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_239 = local_t2p_l354_3cc7795cc5_235
                                            value_240 = value_239 >= 0.0
                                            value_241 = value_240
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_241:
                                            break
                                        try:
                                            def value_242():
                                                nonlocal local_t2p_l354_3cc7795cc5_235
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_243 = local_t2p_l353_e7ab0aad91_230.get()
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = _Cell(value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = local_t2p_l354_3cc7795cc5_235
                                                        value_246 = _Cell(value_245)
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_244, value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        local_t2p_l355_f589554cb5_247 = value_247
                                                        _roots.scopes[-1].append(local_t2p_l355_f589554cb5_247)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_249 = _Cell("key")
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell(False)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_249, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                local_t2p_l356_bd67c8ae33_251 = value_251
                                                                _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_251)
                                                            with _roots.heap.statement_context:
                                                                value_253 = local_t2p_l355_f589554cb5_247
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell("properties")
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_254, value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_257)
                                                                _stmt_stack[-1].append(value_258)
                                                                local_t2p_l357_942e417ea2_258 = value_258
                                                                _roots.scopes[-1].append(local_t2p_l357_942e417ea2_258)
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    with _roots.heap.statement_context:
                                                                        value_260 = local_t2p_l357_942e417ea2_258
                                                                        value_261 = _Cell(value_260)
                                                                        _stmt_stack[-1].append(value_261)
                                                                        value_262 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_261)
                                                                        value_263 = value_262
                                                                    if not value_263:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_264 = _Cell("key")
                                                                                _stmt_stack[-1].append(value_264)
                                                                                value_265 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_265)
                                                                                value_266 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_264, value_265)
                                                                                _stmt_stack[-1].append(value_266)
                                                                                local_t2p_l358_0a0b7adb78_266 = _roots.bind(_Cell(value_266))
                                                                            with _roots.heap.statement_context:
                                                                                value_268 = local_t2p_l358_0a0b7adb78_266.get()
                                                                                _stmt_stack[-1].append(value_268)
                                                                                value_269 = _Cell(value_268)
                                                                                _stmt_stack[-1].append(value_269)
                                                                                value_270 = local_t2p_l357_942e417ea2_258
                                                                                value_271 = _Cell(value_270)
                                                                                _stmt_stack[-1].append(value_271)
                                                                                value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_271)
                                                                                _stmt_stack[-1].append(value_272)
                                                                                value_273 = _Cell(value_272)
                                                                                _stmt_stack[-1].append(value_273)
                                                                                value_274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_273)
                                                                            with _roots.heap.statement_context:
                                                                                value_275 = _Cell("parts")
                                                                                _stmt_stack[-1].append(value_275)
                                                                                value_276 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_276)
                                                                                value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_275, value_276)
                                                                                _stmt_stack[-1].append(value_277)
                                                                                local_t2p_l359_4d42653e51_277 = _roots.bind(_Cell(value_277))
                                                                            with _roots.heap.statement_context:
                                                                                value_279 = _Cell("merged")
                                                                                _stmt_stack[-1].append(value_279)
                                                                                value_280 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_280)
                                                                                value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_279, value_280)
                                                                                _stmt_stack[-1].append(value_281)
                                                                                local_t2p_l360_0fb3d2e78f_281 = value_281
                                                                                _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_281)
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_283 = _Cell("Object")
                                                                                        _stmt_stack[-1].append(value_283)
                                                                                        value_284 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_284)
                                                                                        value_285 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_283, value_284)
                                                                                        _stmt_stack[-1].append(value_285)
                                                                                        value_286 = _Cell(value_285)
                                                                                        _stmt_stack[-1].append(value_286)
                                                                                        value_287 = _Cell("prototype")
                                                                                        _stmt_stack[-1].append(value_287)
                                                                                        value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                                                                                        _stmt_stack[-1].append(value_288)
                                                                                        value_289 = _Cell(value_288)
                                                                                        _stmt_stack[-1].append(value_289)
                                                                                        value_290 = _Cell("hasOwnProperty")
                                                                                        _stmt_stack[-1].append(value_290)
                                                                                        value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_289, value_290)
                                                                                        _stmt_stack[-1].append(value_291)
                                                                                        local_t2p_l361_5f6d7b4964_291 = value_291
                                                                                        _roots.scopes[-1].append(local_t2p_l361_5f6d7b4964_291)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_293 = local_t2p_l361_5f6d7b4964_291
                                                                                        value_294 = _Cell(value_293)
                                                                                        _stmt_stack[-1].append(value_294)
                                                                                        value_295 = "call"
                                                                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                                                                        _stmt_stack[-1].append(value_296)
                                                                                        value_297 = _Cell(value_296)
                                                                                        _stmt_stack[-1].append(value_297)
                                                                                        value_298 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_294, value_297)
                                                                                        _stmt_stack[-1].append(value_298)
                                                                                        local_t2p_l362_879b73cb89_298 = value_298
                                                                                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_298)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_300 = local_t2p_l361_5f6d7b4964_291
                                                                                        value_301 = _Cell(value_300)
                                                                                        _stmt_stack[-1].append(value_301)
                                                                                        value_302 = local_t2p_l362_879b73cb89_298
                                                                                        value_303 = _Cell(value_302)
                                                                                        _stmt_stack[-1].append(value_303)
                                                                                        value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_301, value_303)
                                                                                        _stmt_stack[-1].append(value_304)
                                                                                        local_t2p_l363_609a962c3d_304 = value_304
                                                                                        _roots.scopes[-1].append(local_t2p_l363_609a962c3d_304)
                                                                                    value_306 = local_t2p_l363_609a962c3d_304
                                                                                    value_307 = _Cell(value_306)
                                                                                    _stmt_stack[-1].append(value_307)
                                                                                    value_308 = local_t2p_l361_5f6d7b4964_291
                                                                                    value_309 = _Cell(value_308)
                                                                                    _stmt_stack[-1].append(value_309)
                                                                                    value_310 = local_t2p_l362_879b73cb89_298
                                                                                    value_311 = _Cell(value_310)
                                                                                    _stmt_stack[-1].append(value_311)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_312 = local_t2p_l330_a7a556d2e6_11.get()
                                                                                            _stmt_stack[-1].append(value_312)
                                                                                            value_313 = _Cell(value_312)
                                                                                            _stmt_stack[-1].append(value_313)
                                                                                            value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                                                                                            _stmt_stack[-1].append(value_314)
                                                                                            value_315 = _Cell(value_314)
                                                                                            _stmt_stack[-1].append(value_315)
                                                                                            value_316 = local_t2p_l358_0a0b7adb78_266.get()
                                                                                            _stmt_stack[-1].append(value_316)
                                                                                            value_317 = _Cell(value_316)
                                                                                            _stmt_stack[-1].append(value_317)
                                                                                            value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                                                                            _stmt_stack[-1].append(value_318)
                                                                                            value_319 = _Cell(value_318)
                                                                                            _stmt_stack[-1].append(value_319)
                                                                                            value_320 = _roots.keep(_Vector([value_315, value_319], 2))
                                                                                            local_t2p_l364_986e6144f4_320 = _roots.bind(_Cell(value_320))
                                                                                        value_322 = _roots.keep(local_t2p_l364_986e6144f4_320)
                                                                                        value_323 = value_322
                                                                                    value_324 = _Cell(value_323)
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_307, value_309, value_311, value_324)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    value_326 = value_325
                                                                                value_327 = _Cell(value_326)
                                                                                _stmt_stack[-1].append(value_327)
                                                                                value_328 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_327)
                                                                                if value_328:
                                                                                    with _roots.heap.statement_context:
                                                                                        raise _Continue()
                                                                                else:
                                                                                    pass
                                                                            with _roots.heap.statement_context:
                                                                                value_329 = local_t2p_l359_4d42653e51_277.get()
                                                                                _stmt_stack[-1].append(value_329)
                                                                                value_330 = _Cell(value_329)
                                                                                _stmt_stack[-1].append(value_330)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_331 = _Vector([], 0)
                                                                                        local_t2p_l365_dc11485d25_331 = _roots.bind(_Cell(value_331))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_333 = _roots.keep(local_t2p_l365_dc11485d25_331)
                                                                                    value_334 = value_333
                                                                                value_335 = _Cell(value_334)
                                                                                _stmt_stack[-1].append(value_335)
                                                                                value_336 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_335)
                                                                                _stmt_stack[-1].append(value_336)
                                                                                value_337 = _Cell(value_336)
                                                                                _stmt_stack[-1].append(value_337)
                                                                                value_338 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_330, value_337)
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_339 = local_t2p_l329_66e44cccec_7.get()
                                                                                        _stmt_stack[-1].append(value_339)
                                                                                        value_340 = _Cell(value_339)
                                                                                        _stmt_stack[-1].append(value_340)
                                                                                        value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340)
                                                                                        _stmt_stack[-1].append(value_341)
                                                                                        value_342 = _Cell(value_341)
                                                                                        _stmt_stack[-1].append(value_342)
                                                                                        value_343 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_342)
                                                                                        _stmt_stack[-1].append(value_343)
                                                                                        local_t2p_l366_a68c10f84e_343 = _roots.bind(_Cell(value_343))
                                                                                    with _roots.heap.statement_context:
                                                                                        value_345 = local_t2p_l366_a68c10f84e_343.get()
                                                                                        _stmt_stack[-1].append(value_345)
                                                                                        value_346 = _Cell(value_345)
                                                                                        _stmt_stack[-1].append(value_346)
                                                                                        value_347 = _Cell(0.0)
                                                                                        _stmt_stack[-1].append(value_347)
                                                                                        value_348 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_346, value_347)
                                                                                        local_t2p_l367_14d9630820_348 = value_348
                                                                                    with _roots.heap.statement_context:
                                                                                        value_350 = None
                                                                                        try:
                                                                                            try:
                                                                                                def value_352():
                                                                                                    nonlocal local_t2p_l354_3cc7795cc5_235, local_t2p_l367_14d9630820_348
                                                                                                    with _roots.heap.statement_context:
                                                                                                        while True:
                                                                                                            try:
                                                                                                                value_353 = local_t2p_l367_14d9630820_348
                                                                                                                value_354 = value_353 >= 0.0
                                                                                                                value_355 = value_354
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            if not value_355:
                                                                                                                break
                                                                                                            try:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_356 = local_t2p_l366_a68c10f84e_343.get()
                                                                                                                        _stmt_stack[-1].append(value_356)
                                                                                                                        value_357 = _Cell(value_356)
                                                                                                                        _stmt_stack[-1].append(value_357)
                                                                                                                        value_358 = local_t2p_l367_14d9630820_348
                                                                                                                        value_359 = _Cell(value_358)
                                                                                                                        _stmt_stack[-1].append(value_359)
                                                                                                                        value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_357, value_359)
                                                                                                                        _stmt_stack[-1].append(value_360)
                                                                                                                        local_t2p_l368_362cc58a57_360 = value_360
                                                                                                                        _roots.scopes[-1].append(local_t2p_l368_362cc58a57_360)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_362 = _Cell("part")
                                                                                                                        _stmt_stack[-1].append(value_362)
                                                                                                                        value_363 = _Cell(False)
                                                                                                                        _stmt_stack[-1].append(value_363)
                                                                                                                        value_364 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_362, value_363)
                                                                                                                        _stmt_stack[-1].append(value_364)
                                                                                                                        local_t2p_l369_94f30f14f9_364 = value_364
                                                                                                                        _roots.scopes[-1].append(local_t2p_l369_94f30f14f9_364)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_366 = local_t2p_l369_94f30f14f9_364
                                                                                                                        value_367 = _Cell(value_366)
                                                                                                                        _stmt_stack[-1].append(value_367)
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_368 = local_t2p_l368_362cc58a57_360
                                                                                                                                        value_369 = _Cell(value_368)
                                                                                                                                        _stmt_stack[-1].append(value_369)
                                                                                                                                        value_370 = _Cell("properties")
                                                                                                                                        _stmt_stack[-1].append(value_370)
                                                                                                                                        value_371 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_369, value_370)
                                                                                                                                        _stmt_stack[-1].append(value_371)
                                                                                                                                        local_t2p_l370_2b87c65c33_371 = value_371
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l370_2b87c65c33_371)
                                                                                                                                    value_373 = local_t2p_l370_2b87c65c33_371
                                                                                                                                    value_374 = value_373.tag
                                                                                                                                    value_375 = value_374 == 0
                                                                                                                                    value_376 = value_375
                                                                                                                                    if not value_375:
                                                                                                                                        value_377 = local_t2p_l370_2b87c65c33_371
                                                                                                                                        value_378 = value_377.tag
                                                                                                                                        value_379 = value_378 == 1
                                                                                                                                        value_376 = value_379
                                                                                                                                    if value_376:
                                                                                                                                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                                        _stmt_stack[-1].append(value_381)
                                                                                                                                        value_380 = value_381
                                                                                                                                    else:
                                                                                                                                        value_382 = local_t2p_l370_2b87c65c33_371
                                                                                                                                        value_383 = _Cell(value_382)
                                                                                                                                        _stmt_stack[-1].append(value_383)
                                                                                                                                        value_384 = local_t2p_l358_0a0b7adb78_266.get()
                                                                                                                                        _stmt_stack[-1].append(value_384)
                                                                                                                                        value_385 = _Cell(value_384)
                                                                                                                                        _stmt_stack[-1].append(value_385)
                                                                                                                                        value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                                                                                                                                        _stmt_stack[-1].append(value_386)
                                                                                                                                        value_387 = _Cell(value_386)
                                                                                                                                        _stmt_stack[-1].append(value_387)
                                                                                                                                        value_388 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_383, value_387)
                                                                                                                                        _stmt_stack[-1].append(value_388)
                                                                                                                                        value_380 = value_388
                                                                                                                                    value_389 = _roots.keep(value_380)
                                                                                                                                local_t2p_l371_6ecd3c440e_389 = value_389
                                                                                                                                _roots.scopes[-1].append(local_t2p_l371_6ecd3c440e_389)
                                                                                                                            value_391 = local_t2p_l371_6ecd3c440e_389
                                                                                                                            value_392 = value_391.tag
                                                                                                                            value_393 = value_392 == 0
                                                                                                                            value_394 = value_393
                                                                                                                            if not value_393:
                                                                                                                                value_395 = local_t2p_l371_6ecd3c440e_389
                                                                                                                                value_396 = value_395.tag
                                                                                                                                value_397 = value_396 == 1
                                                                                                                                value_394 = value_397
                                                                                                                            if value_394:
                                                                                                                                value_399 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:12802")
                                                                                                                                _stmt_stack[-1].append(value_399)
                                                                                                                                value_400 = _Cell("undeclaredConstraint")
                                                                                                                                _stmt_stack[-1].append(value_400)
                                                                                                                                value_401 = _Cell(1.0)
                                                                                                                                _stmt_stack[-1].append(value_401)
                                                                                                                                value_402 = _Cell("function undeclaredConstraint(member) {\n    const extra = member.additionalProperties;\n    if (extra === undefined || extra === false || typeof extra !== \"object\" || extra === null)\n        return null;\n    return Object.keys(extra).length ? extra : null;\n}")
                                                                                                                                _stmt_stack[-1].append(value_402)
                                                                                                                                value_403 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_403)
                                                                                                                                value_404 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_404)
                                                                                                                                def value_405():
                                                                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                                                                        return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                                                                    def clone():
                                                                                                                                        return value_405()
                                                                                                                                    return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b), (state, ))
                                                                                                                                value_406 = _roots.keep(value_405())
                                                                                                                                value_407 = _Cell(value_406)
                                                                                                                                _stmt_stack[-1].append(value_407)
                                                                                                                                value_408 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_399, value_400, value_401, value_402, value_403, value_404, value_407)
                                                                                                                                _stmt_stack[-1].append(value_408)
                                                                                                                                value_409 = _Cell(value_408)
                                                                                                                                _stmt_stack[-1].append(value_409)
                                                                                                                                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                                _stmt_stack[-1].append(value_410)
                                                                                                                                value_411 = _Cell(value_410)
                                                                                                                                _stmt_stack[-1].append(value_411)
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    try:
                                                                                                                                        value_412 = local_t2p_l368_362cc58a57_360
                                                                                                                                        value_413 = _Cell(value_412)
                                                                                                                                        value_414 = _Vector([value_413], 1)
                                                                                                                                        local_t2p_l372_e9c71ca793_414 = _roots.bind(_Cell(value_414))
                                                                                                                                    finally:
                                                                                                                                        if _stmt_heap.tables:
                                                                                                                                            _stmt_heap.work += 1
                                                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                _stmt_heap.collect()
                                                                                                                                    value_416 = _roots.keep(local_t2p_l372_e9c71ca793_414)
                                                                                                                                    value_417 = value_416
                                                                                                                                value_418 = _Cell(value_417)
                                                                                                                                _stmt_stack[-1].append(value_418)
                                                                                                                                value_419 = _Cell("undeclaredConstraint")
                                                                                                                                _stmt_stack[-1].append(value_419)
                                                                                                                                value_420 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_420)
                                                                                                                                value_421 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_409, value_411, value_418, value_419, value_420)
                                                                                                                                _stmt_stack[-1].append(value_421)
                                                                                                                                value_398 = value_421
                                                                                                                            else:
                                                                                                                                value_422 = local_t2p_l371_6ecd3c440e_389
                                                                                                                                value_398 = value_422
                                                                                                                            value_423 = _roots.keep(value_398)
                                                                                                                        value_424 = _Cell(value_423)
                                                                                                                        _stmt_stack[-1].append(value_424)
                                                                                                                        value_425 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_367, value_424)
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_426 = local_t2p_l369_94f30f14f9_364
                                                                                                                                value_427 = _Cell(value_426)
                                                                                                                                _stmt_stack[-1].append(value_427)
                                                                                                                                value_428 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_427)
                                                                                                                                _stmt_stack[-1].append(value_428)
                                                                                                                                value_429 = _Cell(value_428)
                                                                                                                                _stmt_stack[-1].append(value_429)
                                                                                                                                value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                                                                _stmt_stack[-1].append(value_430)
                                                                                                                                value_431 = _Cell(value_430)
                                                                                                                                _stmt_stack[-1].append(value_431)
                                                                                                                                value_432 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_429, value_431)
                                                                                                                                value_433 = value_432
                                                                                                                                value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_433,))
                                                                                                                                _stmt_stack[-1].append(value_434)
                                                                                                                                local_t2p_l373_fd1ef3ff75_434 = value_434
                                                                                                                                _roots.scopes[-1].append(local_t2p_l373_fd1ef3ff75_434)
                                                                                                                            value_436 = local_t2p_l373_fd1ef3ff75_434
                                                                                                                            value_437 = _Cell(value_436)
                                                                                                                            _stmt_stack[-1].append(value_437)
                                                                                                                            value_438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_437)
                                                                                                                            if value_438:
                                                                                                                                value_440 = local_t2p_l373_fd1ef3ff75_434
                                                                                                                                value_439 = value_440
                                                                                                                            else:
                                                                                                                                value_441 = local_t2p_l369_94f30f14f9_364
                                                                                                                                value_442 = _Cell(value_441)
                                                                                                                                _stmt_stack[-1].append(value_442)
                                                                                                                                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_442)
                                                                                                                                _stmt_stack[-1].append(value_443)
                                                                                                                                value_444 = _Cell(value_443)
                                                                                                                                _stmt_stack[-1].append(value_444)
                                                                                                                                value_445 = _Cell("undefined")
                                                                                                                                _stmt_stack[-1].append(value_445)
                                                                                                                                value_446 = _Cell(True)
                                                                                                                                _stmt_stack[-1].append(value_446)
                                                                                                                                value_447 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_445, value_446)
                                                                                                                                _stmt_stack[-1].append(value_447)
                                                                                                                                value_448 = _Cell(value_447)
                                                                                                                                _stmt_stack[-1].append(value_448)
                                                                                                                                value_449 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_444, value_448)
                                                                                                                                value_450 = value_449
                                                                                                                                value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_450,))
                                                                                                                                _stmt_stack[-1].append(value_451)
                                                                                                                                value_439 = value_451
                                                                                                                            value_452 = _roots.keep(value_439)
                                                                                                                        value_453 = _Cell(value_452)
                                                                                                                        _stmt_stack[-1].append(value_453)
                                                                                                                        value_454 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_453)
                                                                                                                        if value_454:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                raise _Continue()
                                                                                                                        else:
                                                                                                                            pass
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_455 = local_t2p_l359_4d42653e51_277.get()
                                                                                                                                _stmt_stack[-1].append(value_455)
                                                                                                                                value_456 = _Cell(value_455)
                                                                                                                                _stmt_stack[-1].append(value_456)
                                                                                                                                value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456)
                                                                                                                                _stmt_stack[-1].append(value_457)
                                                                                                                                local_t2p_l374_9ec5c4477e_457 = value_457
                                                                                                                                _roots.scopes[-1].append(local_t2p_l374_9ec5c4477e_457)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_459 = local_t2p_l374_9ec5c4477e_457
                                                                                                                                value_460 = _Cell(value_459)
                                                                                                                                _stmt_stack[-1].append(value_460)
                                                                                                                                value_461 = "some"
                                                                                                                                value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_461,))
                                                                                                                                _stmt_stack[-1].append(value_462)
                                                                                                                                value_463 = _Cell(value_462)
                                                                                                                                _stmt_stack[-1].append(value_463)
                                                                                                                                value_464 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_460, value_463)
                                                                                                                                _stmt_stack[-1].append(value_464)
                                                                                                                                local_t2p_l375_d66d67585e_464 = value_464
                                                                                                                                _roots.scopes[-1].append(local_t2p_l375_d66d67585e_464)
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_466 = local_t2p_l374_9ec5c4477e_457
                                                                                                                                value_467 = _Cell(value_466)
                                                                                                                                _stmt_stack[-1].append(value_467)
                                                                                                                                value_468 = local_t2p_l375_d66d67585e_464
                                                                                                                                value_469 = _Cell(value_468)
                                                                                                                                _stmt_stack[-1].append(value_469)
                                                                                                                                value_470 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_467, value_469)
                                                                                                                                _stmt_stack[-1].append(value_470)
                                                                                                                                local_t2p_l376_fb16f85676_470 = value_470
                                                                                                                                _roots.scopes[-1].append(local_t2p_l376_fb16f85676_470)
                                                                                                                            value_472 = local_t2p_l376_fb16f85676_470
                                                                                                                            value_473 = _Cell(value_472)
                                                                                                                            _stmt_stack[-1].append(value_473)
                                                                                                                            value_474 = local_t2p_l374_9ec5c4477e_457
                                                                                                                            value_475 = _Cell(value_474)
                                                                                                                            _stmt_stack[-1].append(value_475)
                                                                                                                            value_476 = local_t2p_l375_d66d67585e_464
                                                                                                                            value_477 = _Cell(value_476)
                                                                                                                            _stmt_stack[-1].append(value_477)
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_478 = _Cell("")
                                                                                                                                    _stmt_stack[-1].append(value_478)
                                                                                                                                    value_479 = _Cell(1.0)
                                                                                                                                    _stmt_stack[-1].append(value_479)
                                                                                                                                    value_480 = _Cell("(seen) => JSON.stringify(seen) === JSON.stringify(part)")
                                                                                                                                    _stmt_stack[-1].append(value_480)
                                                                                                                                    value_481 = _Cell(False)
                                                                                                                                    _stmt_stack[-1].append(value_481)
                                                                                                                                    value_482 = _Cell(True)
                                                                                                                                    _stmt_stack[-1].append(value_482)
                                                                                                                                    value_483 = local_t2p_l369_94f30f14f9_364
                                                                                                                                    value_484 = _Cell(value_483)
                                                                                                                                    _stmt_stack[-1].append(value_484)
                                                                                                                                    def value_485(capture0):
                                                                                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                                                                                            return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                                                                        def clone():
                                                                                                                                            value_486 = capture0.get()
                                                                                                                                            value_487 = _Cell(value_486)
                                                                                                                                            return value_485(value_487)
                                                                                                                                        return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f83b3c6e22), (state, capture0,))
                                                                                                                                    value_488 = _roots.keep(value_485(value_484))
                                                                                                                                    value_489 = _Cell(value_488)
                                                                                                                                    _stmt_stack[-1].append(value_489)
                                                                                                                                    value_490 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_478, value_479, value_480, value_481, value_482, value_489)
                                                                                                                                    _stmt_stack[-1].append(value_490)
                                                                                                                                    value_491 = _Cell(value_490)
                                                                                                                                    _stmt_stack[-1].append(value_491)
                                                                                                                                    value_492 = _roots.keep(_Vector([value_491], 1))
                                                                                                                                    local_t2p_l377_3c3776ac74_492 = _roots.bind(_Cell(value_492))
                                                                                                                                value_494 = _roots.keep(local_t2p_l377_3c3776ac74_492)
                                                                                                                                value_495 = value_494
                                                                                                                            value_496 = _Cell(value_495)
                                                                                                                            _stmt_stack[-1].append(value_496)
                                                                                                                            value_497 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_473, value_475, value_477, value_496)
                                                                                                                            _stmt_stack[-1].append(value_497)
                                                                                                                            value_498 = value_497
                                                                                                                        value_499 = _Cell(value_498)
                                                                                                                        _stmt_stack[-1].append(value_499)
                                                                                                                        value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_499)
                                                                                                                        value_501 = not (value_500)
                                                                                                                        value_502 = value_501
                                                                                                                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_502,))
                                                                                                                        _stmt_stack[-1].append(value_503)
                                                                                                                        value_504 = _Cell(value_503)
                                                                                                                        _stmt_stack[-1].append(value_504)
                                                                                                                        value_505 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_504)
                                                                                                                        if value_505:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                with _roots.heap.scope_context:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_506 = local_t2p_l359_4d42653e51_277.get()
                                                                                                                                        _stmt_stack[-1].append(value_506)
                                                                                                                                        value_507 = _Cell(value_506)
                                                                                                                                        _stmt_stack[-1].append(value_507)
                                                                                                                                        value_508 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_507)
                                                                                                                                        _stmt_stack[-1].append(value_508)
                                                                                                                                        local_t2p_l378_4cbf8bf8ea_508 = value_508
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l378_4cbf8bf8ea_508)
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_510 = local_t2p_l378_4cbf8bf8ea_508
                                                                                                                                        value_511 = _Cell(value_510)
                                                                                                                                        _stmt_stack[-1].append(value_511)
                                                                                                                                        value_512 = "push"
                                                                                                                                        value_513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_512,))
                                                                                                                                        _stmt_stack[-1].append(value_513)
                                                                                                                                        value_514 = _Cell(value_513)
                                                                                                                                        _stmt_stack[-1].append(value_514)
                                                                                                                                        value_515 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_511, value_514)
                                                                                                                                        _stmt_stack[-1].append(value_515)
                                                                                                                                        local_t2p_l379_bc5cb47596_515 = value_515
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l379_bc5cb47596_515)
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_517 = local_t2p_l378_4cbf8bf8ea_508
                                                                                                                                        value_518 = _Cell(value_517)
                                                                                                                                        _stmt_stack[-1].append(value_518)
                                                                                                                                        value_519 = local_t2p_l379_bc5cb47596_515
                                                                                                                                        value_520 = _Cell(value_519)
                                                                                                                                        _stmt_stack[-1].append(value_520)
                                                                                                                                        value_521 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_518, value_520)
                                                                                                                                        _stmt_stack[-1].append(value_521)
                                                                                                                                        local_t2p_l380_2a14d53fa9_521 = value_521
                                                                                                                                        _roots.scopes[-1].append(local_t2p_l380_2a14d53fa9_521)
                                                                                                                                    value_523 = local_t2p_l380_2a14d53fa9_521
                                                                                                                                    value_524 = _Cell(value_523)
                                                                                                                                    _stmt_stack[-1].append(value_524)
                                                                                                                                    value_525 = local_t2p_l378_4cbf8bf8ea_508
                                                                                                                                    value_526 = _Cell(value_525)
                                                                                                                                    _stmt_stack[-1].append(value_526)
                                                                                                                                    value_527 = local_t2p_l379_bc5cb47596_515
                                                                                                                                    value_528 = _Cell(value_527)
                                                                                                                                    _stmt_stack[-1].append(value_528)
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_529 = local_t2p_l369_94f30f14f9_364
                                                                                                                                            value_530 = _Cell(value_529)
                                                                                                                                            _stmt_stack[-1].append(value_530)
                                                                                                                                            value_531 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_530)
                                                                                                                                            _stmt_stack[-1].append(value_531)
                                                                                                                                            value_532 = _Cell(value_531)
                                                                                                                                            _stmt_stack[-1].append(value_532)
                                                                                                                                            value_533 = _roots.keep(_Vector([value_532], 1))
                                                                                                                                            local_t2p_l381_1f63369ed3_533 = _roots.bind(_Cell(value_533))
                                                                                                                                        value_535 = _roots.keep(local_t2p_l381_1f63369ed3_533)
                                                                                                                                        value_536 = value_535
                                                                                                                                    value_537 = _Cell(value_536)
                                                                                                                                    _stmt_stack[-1].append(value_537)
                                                                                                                                    value_538 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_524, value_526, value_528, value_537)
                                                                                                                                    _stmt_stack[-1].append(value_538)
                                                                                                                                    value_539 = value_538
                                                                                                                        else:
                                                                                                                            pass
                                                                                                            except _Continue:
                                                                                                                pass
                                                                                                            except _Break:
                                                                                                                break
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_540 = local_t2p_l366_a68c10f84e_343.get()
                                                                                                                    _stmt_stack[-1].append(value_540)
                                                                                                                    value_541 = _Cell(value_540)
                                                                                                                    _stmt_stack[-1].append(value_541)
                                                                                                                    value_542 = local_t2p_l367_14d9630820_348
                                                                                                                    value_543 = value_542 + 1.0
                                                                                                                    value_544 = _Cell(value_543)
                                                                                                                    _stmt_stack[-1].append(value_544)
                                                                                                                    value_545 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_541, value_544)
                                                                                                                    local_t2p_l367_14d9630820_348 = value_545
                                                                                                            except _Continue:
                                                                                                                continue
                                                                                                            except _Break:
                                                                                                                break
                                                                                                value_352()
                                                                                            except _Thrown as value_351:
                                                                                                if value_351.type_key == "_exception_e18b50ad06c684":
                                                                                                    with _roots.heap.scope_context:
                                                                                                        local_t2p_l382_eec980ca0d_545 = _roots.bind(_Cell(value_351.value))
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_547 = None
                                                                                                            try:
                                                                                                                try:
                                                                                                                    def value_549():
                                                                                                                        nonlocal local_t2p_l354_3cc7795cc5_235, local_t2p_l367_14d9630820_348
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_550 = local_t2p_l366_a68c10f84e_343.get()
                                                                                                                            _stmt_stack[-1].append(value_550)
                                                                                                                            value_551 = _Cell(value_550)
                                                                                                                            _stmt_stack[-1].append(value_551)
                                                                                                                            value_552 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_551)
                                                                                                                    value_549()
                                                                                                                except _Thrown as value_548:
                                                                                                                    if value_548.type_key == "_exception_e18b50ad06c684":
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            local_t2p_l383_c3ad26a57c_552 = _roots.bind(_Cell(value_548.value))
                                                                                                                    else:
                                                                                                                        raise
                                                                                                            except BaseException as value_548:
                                                                                                                value_547 = value_548
                                                                                                            if not isinstance(value_547, (_Exit, _Abort)):
                                                                                                                try:
                                                                                                                    with _Unwinding(state, value_547):
                                                                                                                        pass
                                                                                                                except BaseException as value_548:
                                                                                                                    value_547 = value_548
                                                                                                            if value_547 is not None:
                                                                                                                raise value_547
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_554 = local_t2p_l382_eec980ca0d_545.get()
                                                                                                            _stmt_stack[-1].append(value_554)
                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_554, True)
                                                                                                else:
                                                                                                    raise
                                                                                        except BaseException as value_351:
                                                                                            value_350 = value_351
                                                                                        if not isinstance(value_350, (_Exit, _Abort)):
                                                                                            try:
                                                                                                with _Unwinding(state, value_350):
                                                                                                    def value_555():
                                                                                                        nonlocal local_t2p_l354_3cc7795cc5_235, local_t2p_l367_14d9630820_348
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_556 = local_t2p_l366_a68c10f84e_343.get()
                                                                                                            _stmt_stack[-1].append(value_556)
                                                                                                            value_557 = _Cell(value_556)
                                                                                                            _stmt_stack[-1].append(value_557)
                                                                                                            value_558 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_557)
                                                                                                    value_555()
                                                                                            except BaseException as value_351:
                                                                                                value_350 = value_351
                                                                                        if value_350 is not None:
                                                                                            raise value_350
                                                                            with _roots.heap.statement_context:
                                                                                value_559 = local_t2p_l360_0fb3d2e78f_281
                                                                                value_560 = _Cell(value_559)
                                                                                _stmt_stack[-1].append(value_560)
                                                                                value_561 = local_t2p_l359_4d42653e51_277.get()
                                                                                _stmt_stack[-1].append(value_561)
                                                                                value_562 = _Cell(value_561)
                                                                                _stmt_stack[-1].append(value_562)
                                                                                value_563 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_562)
                                                                                _stmt_stack[-1].append(value_563)
                                                                                value_564 = _Cell(value_563)
                                                                                _stmt_stack[-1].append(value_564)
                                                                                value_565 = _Cell("length")
                                                                                _stmt_stack[-1].append(value_565)
                                                                                value_566 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_564, value_565)
                                                                                _stmt_stack[-1].append(value_566)
                                                                                value_567 = _Cell(value_566)
                                                                                _stmt_stack[-1].append(value_567)
                                                                                value_568 = 1.0
                                                                                value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_568,))
                                                                                _stmt_stack[-1].append(value_569)
                                                                                value_570 = _Cell(value_569)
                                                                                _stmt_stack[-1].append(value_570)
                                                                                value_571 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_567, value_570)
                                                                                value_572 = value_571
                                                                                value_573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_572,))
                                                                                _stmt_stack[-1].append(value_573)
                                                                                value_574 = _Cell(value_573)
                                                                                _stmt_stack[-1].append(value_574)
                                                                                value_575 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_574)
                                                                                if value_575:
                                                                                    value_577 = local_t2p_l359_4d42653e51_277.get()
                                                                                    _stmt_stack[-1].append(value_577)
                                                                                    value_578 = _Cell(value_577)
                                                                                    _stmt_stack[-1].append(value_578)
                                                                                    value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_578)
                                                                                    _stmt_stack[-1].append(value_579)
                                                                                    value_580 = _Cell(value_579)
                                                                                    _stmt_stack[-1].append(value_580)
                                                                                    value_581 = 0.0
                                                                                    value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_581,))
                                                                                    _stmt_stack[-1].append(value_582)
                                                                                    value_583 = _Cell(value_582)
                                                                                    _stmt_stack[-1].append(value_583)
                                                                                    value_584 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_580, value_583)
                                                                                    _stmt_stack[-1].append(value_584)
                                                                                    value_576 = value_584
                                                                                else:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_585 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:13220")
                                                                                            _stmt_stack[-1].append(value_585)
                                                                                            value_586 = _Cell("foldObjects")
                                                                                            _stmt_stack[-1].append(value_586)
                                                                                            value_587 = _Cell(1.0)
                                                                                            _stmt_stack[-1].append(value_587)
                                                                                            value_588 = _Cell("function foldObjects(members) {\n    const objects = [];\n    for (const member of members) {\n        // A boolean subschema is legal JSON Schema and carries no keywords to fold.\n        if (typeof member !== \"object\" || member.type !== \"object\")\n            return null;\n        for (const key in member) {\n            if (!FOLDABLE_KEYS.has(key))\n                return null;\n        }\n        objects.push(member);\n    }\n    const properties = {};\n    const required = new Set();\n    for (const object of objects) {\n        for (const key in object.properties) {\n            // `in` would report a `__proto__` key as already present via the prototype chain and skip it.\n            if (Object.prototype.hasOwnProperty.call(properties, key))\n                continue;\n            // Every member constrains this key: the ones that declare it say how, and a `catchall` member constrains it too even though it does not name it. The key has to satisfy all of them, which is the same intersection one level down.\n            const parts = [];\n            for (const other of objects) {\n                const part = other.properties?.[key] ?? undeclaredConstraint(other);\n                if (part === null || part === undefined)\n                    continue;\n                if (!parts.some((seen) => JSON.stringify(seen) === JSON.stringify(part)))\n                    parts.push(part);\n            }\n            const merged = parts.length === 1\n                ? parts[0]\n                : (foldObjects(parts) ?? { allOf: parts });\n            assignProp(properties, key, merged);\n        }\n        for (const key of object.required ?? [])\n            required.add(key);\n    }\n    const folded = { type: \"object\", properties };\n    if (required.size)\n        folded.required = [...required];\n    // A key no member declares is rejected only when every member rejects it, so the fold is closed only when every member is. Otherwise it carries whatever the `catchall` members demand of such a key.\n    if (objects.every((object) => object.additionalProperties === false)) {\n        folded.additionalProperties = false;\n    }\n    else {\n        const constraints = [];\n        for (const object of objects) {\n            const constraint = undeclaredConstraint(object);\n            if (constraint && !constraints.some((seen) => JSON.stringify(seen) === JSON.stringify(constraint)))\n                constraints.push(constraint);\n        }\n        if (constraints.length === 1)\n            folded.additionalProperties = constraints[0];\n        else if (constraints.length > 1)\n            folded.additionalProperties = { allOf: constraints };\n    }\n    return folded;\n}")
                                                                                            _stmt_stack[-1].append(value_588)
                                                                                            value_589 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_589)
                                                                                            value_590 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_590)
                                                                                            def value_591():
                                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                                    return unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                                def clone():
                                                                                                    return value_591()
                                                                                                return _Function(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038, invoke, clone, state._function_code(unit_3a82fba7b74a.fn____npm_cache_packages_e149b34141797f1bdf_4e19576038), (state, ))
                                                                                            value_592 = _roots.keep(value_591())
                                                                                            value_593 = _Cell(value_592)
                                                                                            _stmt_stack[-1].append(value_593)
                                                                                            value_594 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_585, value_586, value_587, value_588, value_589, value_590, value_593)
                                                                                            _stmt_stack[-1].append(value_594)
                                                                                            value_595 = _Cell(value_594)
                                                                                            _stmt_stack[-1].append(value_595)
                                                                                            value_596 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_596)
                                                                                            value_597 = _Cell(value_596)
                                                                                            _stmt_stack[-1].append(value_597)
                                                                                            def value_598():
                                                                                                nonlocal local_t2p_l354_3cc7795cc5_235
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_599 = local_t2p_l359_4d42653e51_277.get()
                                                                                                        _stmt_stack[-1].append(value_599)
                                                                                                        value_600 = _Cell(value_599)
                                                                                                        _stmt_stack[-1].append(value_600)
                                                                                                        value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600)
                                                                                                        _stmt_stack[-1].append(value_601)
                                                                                                        value_602 = _Cell(value_601)
                                                                                                        _stmt_stack[-1].append(value_602)
                                                                                                        value_603 = _roots.keep(_Vector([value_602], 1))
                                                                                                        local_t2p_l384_0b8bfe78f7_603 = _roots.bind(_Cell(value_603))
                                                                                                    value_605 = _roots.keep(local_t2p_l384_0b8bfe78f7_603)
                                                                                                    value_606 = value_605
                                                                                                return value_606
                                                                                            value_607 = _roots.keep(value_598())
                                                                                            value_608 = _Cell(value_607)
                                                                                            _stmt_stack[-1].append(value_608)
                                                                                            value_609 = _Cell("foldObjects")
                                                                                            _stmt_stack[-1].append(value_609)
                                                                                            value_610 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_610)
                                                                                            value_611 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_595, value_597, value_608, value_609, value_610)
                                                                                            _stmt_stack[-1].append(value_611)
                                                                                            local_t2p_l385_56d5c46ce1_611 = value_611
                                                                                            _roots.scopes[-1].append(local_t2p_l385_56d5c46ce1_611)
                                                                                        value_613 = local_t2p_l385_56d5c46ce1_611
                                                                                        value_614 = value_613.tag
                                                                                        value_615 = value_614 == 0
                                                                                        value_616 = value_615
                                                                                        if not value_615:
                                                                                            value_617 = local_t2p_l385_56d5c46ce1_611
                                                                                            value_618 = value_617.tag
                                                                                            value_619 = value_618 == 1
                                                                                            value_616 = value_619
                                                                                        if value_616:
                                                                                            def value_621():
                                                                                                nonlocal local_t2p_l354_3cc7795cc5_235
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_622 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                        _stmt_stack[-1].append(value_622)
                                                                                                        local_t2p_l386_24bcf44e94_622 = value_622
                                                                                                        _roots.scopes[-1].append(local_t2p_l386_24bcf44e94_622)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_624 = local_t2p_l386_24bcf44e94_622
                                                                                                        value_625 = _Cell(value_624)
                                                                                                        _stmt_stack[-1].append(value_625)
                                                                                                        value_626 = _Cell("allOf")
                                                                                                        _stmt_stack[-1].append(value_626)
                                                                                                        value_627 = local_t2p_l359_4d42653e51_277.get()
                                                                                                        _stmt_stack[-1].append(value_627)
                                                                                                        value_628 = _Cell(value_627)
                                                                                                        _stmt_stack[-1].append(value_628)
                                                                                                        value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628)
                                                                                                        _stmt_stack[-1].append(value_629)
                                                                                                        value_630 = _Cell(value_629)
                                                                                                        _stmt_stack[-1].append(value_630)
                                                                                                        value_631 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_625, value_626, value_630)
                                                                                                    value_632 = local_t2p_l386_24bcf44e94_622
                                                                                                    value_633 = value_632
                                                                                                return value_633
                                                                                            value_634 = _roots.keep(value_621())
                                                                                            value_620 = value_634
                                                                                        else:
                                                                                            value_635 = local_t2p_l385_56d5c46ce1_611
                                                                                            value_620 = value_635
                                                                                        value_636 = _roots.keep(value_620)
                                                                                    value_576 = value_636
                                                                                value_637 = _Cell(value_576)
                                                                                _stmt_stack[-1].append(value_637)
                                                                                value_638 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_560, value_637)
                                                                            with _roots.heap.statement_context:
                                                                                value_639 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                _stmt_stack[-1].append(value_639)
                                                                                value_640 = _Cell(value_639)
                                                                                _stmt_stack[-1].append(value_640)
                                                                                value_641 = _Cell("assignProp")
                                                                                _stmt_stack[-1].append(value_641)
                                                                                value_642 = _Cell("assignProp")
                                                                                _stmt_stack[-1].append(value_642)
                                                                                value_643 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_640, value_641, value_642)
                                                                                _stmt_stack[-1].append(value_643)
                                                                                value_644 = _Cell(value_643)
                                                                                _stmt_stack[-1].append(value_644)
                                                                                value_645 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_645)
                                                                                value_646 = _Cell(value_645)
                                                                                _stmt_stack[-1].append(value_646)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_647 = local_t2p_l330_a7a556d2e6_11.get()
                                                                                        _stmt_stack[-1].append(value_647)
                                                                                        value_648 = _Cell(value_647)
                                                                                        _stmt_stack[-1].append(value_648)
                                                                                        value_649 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_648)
                                                                                        _stmt_stack[-1].append(value_649)
                                                                                        value_650 = _Cell(value_649)
                                                                                        _stmt_stack[-1].append(value_650)
                                                                                        value_651 = local_t2p_l358_0a0b7adb78_266.get()
                                                                                        _stmt_stack[-1].append(value_651)
                                                                                        value_652 = _Cell(value_651)
                                                                                        _stmt_stack[-1].append(value_652)
                                                                                        value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652)
                                                                                        _stmt_stack[-1].append(value_653)
                                                                                        value_654 = _Cell(value_653)
                                                                                        _stmt_stack[-1].append(value_654)
                                                                                        value_655 = local_t2p_l360_0fb3d2e78f_281
                                                                                        value_656 = _Cell(value_655)
                                                                                        _stmt_stack[-1].append(value_656)
                                                                                        value_657 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_656)
                                                                                        _stmt_stack[-1].append(value_657)
                                                                                        value_658 = _Cell(value_657)
                                                                                        _stmt_stack[-1].append(value_658)
                                                                                        value_659 = _roots.keep(_Vector([value_650, value_654, value_658], 3))
                                                                                        local_t2p_l387_4172b1a838_659 = _roots.bind(_Cell(value_659))
                                                                                    value_661 = _roots.keep(local_t2p_l387_4172b1a838_659)
                                                                                    value_662 = value_661
                                                                                value_663 = _Cell(value_662)
                                                                                _stmt_stack[-1].append(value_663)
                                                                                value_664 = _Cell("assignProp")
                                                                                _stmt_stack[-1].append(value_664)
                                                                                value_665 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_665)
                                                                                value_666 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_644, value_646, value_663, value_664, value_665)
                                                                                _stmt_stack[-1].append(value_666)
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
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_667 = local_t2p_l355_f589554cb5_247
                                                                        value_668 = _Cell(value_667)
                                                                        _stmt_stack[-1].append(value_668)
                                                                        value_669 = _Cell("required")
                                                                        _stmt_stack[-1].append(value_669)
                                                                        value_670 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_668, value_669)
                                                                        _stmt_stack[-1].append(value_670)
                                                                        local_t2p_l388_6f31287587_670 = value_670
                                                                        _roots.scopes[-1].append(local_t2p_l388_6f31287587_670)
                                                                    value_672 = local_t2p_l388_6f31287587_670
                                                                    value_673 = value_672.tag
                                                                    value_674 = value_673 == 0
                                                                    value_675 = value_674
                                                                    if not value_674:
                                                                        value_676 = local_t2p_l388_6f31287587_670
                                                                        value_677 = value_676.tag
                                                                        value_678 = value_677 == 1
                                                                        value_675 = value_678
                                                                    if value_675:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_680 = _Vector([], 0)
                                                                                local_t2p_l389_3da7494dc8_680 = _roots.bind(_Cell(value_680))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_682 = _roots.keep(local_t2p_l389_3da7494dc8_680)
                                                                            value_683 = value_682
                                                                        value_684 = _Cell(value_683)
                                                                        _stmt_stack[-1].append(value_684)
                                                                        value_685 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_684)
                                                                        _stmt_stack[-1].append(value_685)
                                                                        value_679 = value_685
                                                                    else:
                                                                        value_686 = local_t2p_l388_6f31287587_670
                                                                        value_679 = value_686
                                                                    value_687 = _roots.keep(value_679)
                                                                value_688 = _Cell(value_687)
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_688)
                                                                _stmt_stack[-1].append(value_689)
                                                                local_t2p_l390_a7b6cdc305_689 = _roots.bind(_Cell(value_689))
                                                            with _roots.heap.statement_context:
                                                                value_691 = local_t2p_l390_a7b6cdc305_689.get()
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = _Cell(value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                value_693 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_693)
                                                                value_694 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_692, value_693)
                                                                local_t2p_l391_0a6d4143c5_694 = value_694
                                                            with _roots.heap.statement_context:
                                                                value_696 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_698 = local_t2p_l391_0a6d4143c5_694
                                                                                    value_699 = value_698 >= 0.0
                                                                                    value_700 = value_699
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_700:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_701 = local_t2p_l390_a7b6cdc305_689.get()
                                                                                            _stmt_stack[-1].append(value_701)
                                                                                            value_702 = _Cell(value_701)
                                                                                            _stmt_stack[-1].append(value_702)
                                                                                            value_703 = local_t2p_l391_0a6d4143c5_694
                                                                                            value_704 = _Cell(value_703)
                                                                                            _stmt_stack[-1].append(value_704)
                                                                                            value_705 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_702, value_704)
                                                                                            _stmt_stack[-1].append(value_705)
                                                                                            local_t2p_l392_0156687b58_705 = _roots.bind(_Cell(value_705))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_707():
                                                                                                nonlocal local_t2p_l354_3cc7795cc5_235, local_t2p_l391_0a6d4143c5_694
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_708 = local_t2p_l331_04a0b96ad3_15.get()
                                                                                                        _stmt_stack[-1].append(value_708)
                                                                                                        value_709 = _Cell(value_708)
                                                                                                        _stmt_stack[-1].append(value_709)
                                                                                                        value_710 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_709)
                                                                                                        _stmt_stack[-1].append(value_710)
                                                                                                        local_t2p_l393_684f42a4bb_710 = value_710
                                                                                                        _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_710)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_712 = local_t2p_l393_684f42a4bb_710
                                                                                                        value_713 = _Cell(value_712)
                                                                                                        _stmt_stack[-1].append(value_713)
                                                                                                        value_714 = "add"
                                                                                                        value_715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_714,))
                                                                                                        _stmt_stack[-1].append(value_715)
                                                                                                        value_716 = _Cell(value_715)
                                                                                                        _stmt_stack[-1].append(value_716)
                                                                                                        value_717 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_713, value_716)
                                                                                                        _stmt_stack[-1].append(value_717)
                                                                                                        local_t2p_l394_ee865972b1_717 = value_717
                                                                                                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_717)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_719 = local_t2p_l393_684f42a4bb_710
                                                                                                        value_720 = _Cell(value_719)
                                                                                                        _stmt_stack[-1].append(value_720)
                                                                                                        value_721 = local_t2p_l394_ee865972b1_717
                                                                                                        value_722 = _Cell(value_721)
                                                                                                        _stmt_stack[-1].append(value_722)
                                                                                                        value_723 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_720, value_722)
                                                                                                        _stmt_stack[-1].append(value_723)
                                                                                                        local_t2p_l395_a63f6b0a08_723 = value_723
                                                                                                        _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_723)
                                                                                                    value_725 = local_t2p_l395_a63f6b0a08_723
                                                                                                    value_726 = _Cell(value_725)
                                                                                                    _stmt_stack[-1].append(value_726)
                                                                                                    value_727 = local_t2p_l393_684f42a4bb_710
                                                                                                    value_728 = _Cell(value_727)
                                                                                                    _stmt_stack[-1].append(value_728)
                                                                                                    value_729 = local_t2p_l394_ee865972b1_717
                                                                                                    value_730 = _Cell(value_729)
                                                                                                    _stmt_stack[-1].append(value_730)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_731 = local_t2p_l392_0156687b58_705.get()
                                                                                                            value_732 = _Cell(value_731)
                                                                                                            value_733 = _Vector([value_732], 1)
                                                                                                            local_t2p_l396_9ca710b6bd_733 = _roots.bind(_Cell(value_733))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_735 = _roots.keep(local_t2p_l396_9ca710b6bd_733)
                                                                                                        value_736 = value_735
                                                                                                    value_737 = _Cell(value_736)
                                                                                                    _stmt_stack[-1].append(value_737)
                                                                                                    value_738 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_726, value_728, value_730, value_737)
                                                                                                    _stmt_stack[-1].append(value_738)
                                                                                                    value_739 = value_738
                                                                                                return value_739
                                                                                            value_740 = _roots.keep(value_707())
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_741 = local_t2p_l390_a7b6cdc305_689.get()
                                                                                        _stmt_stack[-1].append(value_741)
                                                                                        value_742 = _Cell(value_741)
                                                                                        _stmt_stack[-1].append(value_742)
                                                                                        value_743 = local_t2p_l391_0a6d4143c5_694
                                                                                        value_744 = value_743 + 1.0
                                                                                        value_745 = _Cell(value_744)
                                                                                        _stmt_stack[-1].append(value_745)
                                                                                        value_746 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_742, value_745)
                                                                                        local_t2p_l391_0a6d4143c5_694 = value_746
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_697:
                                                                        if value_697.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l397_42544d1d8d_746 = _roots.bind(_Cell(value_697.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_748 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_750():
                                                                                                nonlocal local_t2p_l354_3cc7795cc5_235, local_t2p_l391_0a6d4143c5_694
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_751 = local_t2p_l390_a7b6cdc305_689.get()
                                                                                                    _stmt_stack[-1].append(value_751)
                                                                                                    value_752 = _Cell(value_751)
                                                                                                    _stmt_stack[-1].append(value_752)
                                                                                                    value_753 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_752)
                                                                                            value_750()
                                                                                        except _Thrown as value_749:
                                                                                            if value_749.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l398_6356d2a8f4_753 = _roots.bind(_Cell(value_749.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_749:
                                                                                        value_748 = value_749
                                                                                    if not isinstance(value_748, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_748):
                                                                                                pass
                                                                                        except BaseException as value_749:
                                                                                            value_748 = value_749
                                                                                    if value_748 is not None:
                                                                                        raise value_748
                                                                                with _roots.heap.statement_context:
                                                                                    value_755 = local_t2p_l397_42544d1d8d_746.get()
                                                                                    _stmt_stack[-1].append(value_755)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_755, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_697:
                                                                    value_696 = value_697
                                                                if not isinstance(value_696, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_696):
                                                                            with _roots.heap.statement_context:
                                                                                value_756 = local_t2p_l390_a7b6cdc305_689.get()
                                                                                _stmt_stack[-1].append(value_756)
                                                                                value_757 = _Cell(value_756)
                                                                                _stmt_stack[-1].append(value_757)
                                                                                value_758 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_757)
                                                                    except BaseException as value_697:
                                                                        value_696 = value_697
                                                                if value_696 is not None:
                                                                    raise value_696
                                            value_242()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_759():
                                                nonlocal local_t2p_l354_3cc7795cc5_235
                                                _stmt_stack.append([])
                                                try:
                                                    value_760 = local_t2p_l353_e7ab0aad91_230.get()
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = local_t2p_l354_3cc7795cc5_235
                                                    value_763 = value_762 + 1.0
                                                    value_764 = _Cell(value_763)
                                                    _stmt_stack[-1].append(value_764)
                                                    value_765 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_761, value_764)
                                                    local_t2p_l354_3cc7795cc5_235 = value_765
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_759()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_238:
                                if value_238.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l399_3667e9a70a_765 = _roots.bind(_Cell(value_238.value))
                                        with _roots.heap.statement_context:
                                            value_767 = None
                                            try:
                                                try:
                                                    def value_769():
                                                        nonlocal local_t2p_l354_3cc7795cc5_235
                                                        with _roots.heap.statement_context:
                                                            value_770 = local_t2p_l353_e7ab0aad91_230.get()
                                                            _stmt_stack[-1].append(value_770)
                                                            value_771 = _Cell(value_770)
                                                            _stmt_stack[-1].append(value_771)
                                                            value_772 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_771)
                                                    value_769()
                                                except _Thrown as value_768:
                                                    if value_768.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l400_502dc902b0_772 = _roots.bind(_Cell(value_768.value))
                                                    else:
                                                        raise
                                            except BaseException as value_768:
                                                value_767 = value_768
                                            if not isinstance(value_767, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_767):
                                                        pass
                                                except BaseException as value_768:
                                                    value_767 = value_768
                                            if value_767 is not None:
                                                raise value_767
                                        _stmt_stack.append([])
                                        try:
                                            value_774 = local_t2p_l399_3667e9a70a_765.get()
                                            _stmt_stack[-1].append(value_774)
                                            raise _Thrown("_exception_e18b50ad06c684", value_774, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_238:
                            value_237 = value_238
                        if not isinstance(value_237, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_237):
                                    _stmt_stack.append([])
                                    try:
                                        value_775 = local_t2p_l353_e7ab0aad91_230.get()
                                        _stmt_stack[-1].append(value_775)
                                        value_776 = _Cell(value_775)
                                        _stmt_stack[-1].append(value_776)
                                        value_777 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_776)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_238:
                                value_237 = value_238
                        if value_237 is not None:
                            raise value_237
            _stmt_stack.append([])
            try:
                value_778 = local_t2p_l332_2e8e5cea2c_19.get()
                _stmt_stack[-1].append(value_778)
                value_779 = _Cell(value_778)
                _stmt_stack[-1].append(value_779)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_780 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_780)
                        local_t2p_l401_708029a851_780 = value_780
                        _roots.scopes[-1].append(local_t2p_l401_708029a851_780)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_782 = local_t2p_l401_708029a851_780
                        value_783 = _Cell(value_782)
                        _stmt_stack[-1].append(value_783)
                        value_784 = _Cell("type")
                        _stmt_stack[-1].append(value_784)
                        value_785 = "object"
                        value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                        _stmt_stack[-1].append(value_786)
                        value_787 = _Cell(value_786)
                        _stmt_stack[-1].append(value_787)
                        value_788 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_783, value_784, value_787)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_789 = local_t2p_l401_708029a851_780
                        value_790 = _Cell(value_789)
                        _stmt_stack[-1].append(value_790)
                        value_791 = _Cell("properties")
                        _stmt_stack[-1].append(value_791)
                        value_792 = local_t2p_l330_a7a556d2e6_11.get()
                        _stmt_stack[-1].append(value_792)
                        value_793 = _Cell(value_792)
                        _stmt_stack[-1].append(value_793)
                        value_794 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_793)
                        _stmt_stack[-1].append(value_794)
                        value_795 = _Cell(value_794)
                        _stmt_stack[-1].append(value_795)
                        value_796 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_790, value_791, value_795)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_797 = local_t2p_l401_708029a851_780
                    value_798 = value_797
                value_799 = _Cell(value_798)
                _stmt_stack[-1].append(value_799)
                value_800 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_779, value_799)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_801 = local_t2p_l331_04a0b96ad3_15.get()
                _stmt_stack[-1].append(value_801)
                value_802 = _Cell(value_801)
                _stmt_stack[-1].append(value_802)
                value_803 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_802)
                _stmt_stack[-1].append(value_803)
                value_804 = _Cell(value_803)
                _stmt_stack[-1].append(value_804)
                value_805 = _Cell("size")
                _stmt_stack[-1].append(value_805)
                value_806 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_804, value_805)
                _stmt_stack[-1].append(value_806)
                value_807 = _Cell(value_806)
                _stmt_stack[-1].append(value_807)
                value_808 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_807)
                if value_808:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_809 = local_t2p_l332_2e8e5cea2c_19.get()
                                _stmt_stack[-1].append(value_809)
                                value_810 = _Cell(value_809)
                                _stmt_stack[-1].append(value_810)
                                value_811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_810)
                                _stmt_stack[-1].append(value_811)
                                local_t2p_l402_f15f260e94_811 = value_811
                                _roots.scopes[-1].append(local_t2p_l402_f15f260e94_811)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_813 = "required"
                                value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                                local_t2p_l403_6b35d8057f_814 = value_814
                                _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_814)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_816 = _Vector([], 0)
                                            local_t2p_l404_5f22ac6c13_816 = _roots.bind(_Cell(value_816))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_818 = _roots.keep(local_t2p_l404_5f22ac6c13_816)
                                            value_819 = _Cell(value_818)
                                            _stmt_stack[-1].append(value_819)
                                            value_820 = local_t2p_l331_04a0b96ad3_15.get()
                                            _stmt_stack[-1].append(value_820)
                                            value_821 = _Cell(value_820)
                                            _stmt_stack[-1].append(value_821)
                                            value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                            _stmt_stack[-1].append(value_822)
                                            value_823 = _Cell(value_822)
                                            _stmt_stack[-1].append(value_823)
                                            value_824 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_819, value_823)
                                        value_825 = _roots.keep(local_t2p_l404_5f22ac6c13_816)
                                        value_826 = value_825
                                    value_827 = _Cell(value_826)
                                    _stmt_stack[-1].append(value_827)
                                    value_828 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_827)
                                    _stmt_stack[-1].append(value_828)
                                    local_t2p_l405_1e5446f27f_828 = value_828
                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_828)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_830 = local_t2p_l402_f15f260e94_811
                                    value_831 = _Cell(value_830)
                                    _stmt_stack[-1].append(value_831)
                                    value_832 = local_t2p_l403_6b35d8057f_814
                                    value_833 = _Cell(value_832)
                                    _stmt_stack[-1].append(value_833)
                                    value_834 = local_t2p_l405_1e5446f27f_828
                                    value_835 = _Cell(value_834)
                                    _stmt_stack[-1].append(value_835)
                                    value_836 = _Cell(True)
                                    _stmt_stack[-1].append(value_836)
                                    value_837 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_831, value_833, value_835, value_836)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_838 = local_t2p_l405_1e5446f27f_828
                                value_839 = value_838
                            value_840 = _roots.keep(value_839)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_841 = local_t2p_l329_66e44cccec_7.get()
                        _stmt_stack[-1].append(value_841)
                        value_842 = _Cell(value_841)
                        _stmt_stack[-1].append(value_842)
                        value_843 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_842)
                        _stmt_stack[-1].append(value_843)
                        local_t2p_l406_d8306e591d_843 = value_843
                        _roots.scopes[-1].append(local_t2p_l406_d8306e591d_843)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_845 = local_t2p_l406_d8306e591d_843
                        value_846 = _Cell(value_845)
                        _stmt_stack[-1].append(value_846)
                        value_847 = "every"
                        value_848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_847,))
                        _stmt_stack[-1].append(value_848)
                        value_849 = _Cell(value_848)
                        _stmt_stack[-1].append(value_849)
                        value_850 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_846, value_849)
                        _stmt_stack[-1].append(value_850)
                        local_t2p_l407_abe4c55afc_850 = value_850
                        _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_850)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_852 = local_t2p_l406_d8306e591d_843
                        value_853 = _Cell(value_852)
                        _stmt_stack[-1].append(value_853)
                        value_854 = local_t2p_l407_abe4c55afc_850
                        value_855 = _Cell(value_854)
                        _stmt_stack[-1].append(value_855)
                        value_856 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_853, value_855)
                        _stmt_stack[-1].append(value_856)
                        local_t2p_l408_0278637f05_856 = value_856
                        _roots.scopes[-1].append(local_t2p_l408_0278637f05_856)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_858 = local_t2p_l408_0278637f05_856
                    value_859 = _Cell(value_858)
                    _stmt_stack[-1].append(value_859)
                    value_860 = local_t2p_l406_d8306e591d_843
                    value_861 = _Cell(value_860)
                    _stmt_stack[-1].append(value_861)
                    value_862 = local_t2p_l407_abe4c55afc_850
                    value_863 = _Cell(value_862)
                    _stmt_stack[-1].append(value_863)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_864 = _Cell("")
                            _stmt_stack[-1].append(value_864)
                            value_865 = _Cell(1.0)
                            _stmt_stack[-1].append(value_865)
                            value_866 = _Cell("(object) => object.additionalProperties === false")
                            _stmt_stack[-1].append(value_866)
                            value_867 = _Cell(False)
                            _stmt_stack[-1].append(value_867)
                            value_868 = _Cell(True)
                            _stmt_stack[-1].append(value_868)
                            def value_869():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_869()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9), (state, ))
                            value_870 = _roots.keep(value_869())
                            value_871 = _Cell(value_870)
                            _stmt_stack[-1].append(value_871)
                            value_872 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_864, value_865, value_866, value_867, value_868, value_871)
                            _stmt_stack[-1].append(value_872)
                            value_873 = _Cell(value_872)
                            _stmt_stack[-1].append(value_873)
                            value_874 = _roots.keep(_Vector([value_873], 1))
                            local_t2p_l409_9f61996219_874 = _roots.bind(_Cell(value_874))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_876 = _roots.keep(local_t2p_l409_9f61996219_874)
                        value_877 = value_876
                    value_878 = _Cell(value_877)
                    _stmt_stack[-1].append(value_878)
                    value_879 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_859, value_861, value_863, value_878)
                    _stmt_stack[-1].append(value_879)
                    value_880 = value_879
                value_881 = _Cell(value_880)
                _stmt_stack[-1].append(value_881)
                value_882 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_881)
                if value_882:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_883 = local_t2p_l332_2e8e5cea2c_19.get()
                                _stmt_stack[-1].append(value_883)
                                value_884 = _Cell(value_883)
                                _stmt_stack[-1].append(value_884)
                                value_885 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_884)
                                _stmt_stack[-1].append(value_885)
                                local_t2p_l410_988862de5b_885 = value_885
                                _roots.scopes[-1].append(local_t2p_l410_988862de5b_885)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_887 = "additionalProperties"
                                value_888 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_887,))
                                local_t2p_l411_d1da75cbbd_888 = value_888
                                _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_888)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_890 = False
                                    value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_890,))
                                    local_t2p_l412_d6f2a82f83_891 = value_891
                                    _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_891)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_893 = local_t2p_l410_988862de5b_885
                                    value_894 = _Cell(value_893)
                                    _stmt_stack[-1].append(value_894)
                                    value_895 = local_t2p_l411_d1da75cbbd_888
                                    value_896 = _Cell(value_895)
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = local_t2p_l412_d6f2a82f83_891
                                    value_898 = _Cell(value_897)
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = _Cell(True)
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_894, value_896, value_898, value_899)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_901 = local_t2p_l412_d6f2a82f83_891
                                value_902 = value_901
                            value_903 = _roots.keep(value_902)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_904 = _Cell("constraints")
                            _stmt_stack[-1].append(value_904)
                            value_905 = _Cell(False)
                            _stmt_stack[-1].append(value_905)
                            value_906 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_904, value_905)
                            _stmt_stack[-1].append(value_906)
                            local_t2p_l413_db0194291d_906 = _roots.bind(_Cell(value_906))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_908 = local_t2p_l413_db0194291d_906.get()
                            _stmt_stack[-1].append(value_908)
                            value_909 = _Cell(value_908)
                            _stmt_stack[-1].append(value_909)
                            with _roots.heap.scope_context:
                                try:
                                    value_910 = _Vector([], 0)
                                    local_t2p_l414_2e85eb511f_910 = _roots.bind(_Cell(value_910))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_912 = _roots.keep(local_t2p_l414_2e85eb511f_910)
                                value_913 = value_912
                            value_914 = _Cell(value_913)
                            _stmt_stack[-1].append(value_914)
                            value_915 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_914)
                            _stmt_stack[-1].append(value_915)
                            value_916 = _Cell(value_915)
                            _stmt_stack[-1].append(value_916)
                            value_917 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_909, value_916)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_918 = local_t2p_l329_66e44cccec_7.get()
                                    _stmt_stack[-1].append(value_918)
                                    value_919 = _Cell(value_918)
                                    _stmt_stack[-1].append(value_919)
                                    value_920 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_919)
                                    _stmt_stack[-1].append(value_920)
                                    value_921 = _Cell(value_920)
                                    _stmt_stack[-1].append(value_921)
                                    value_922 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_921)
                                    _stmt_stack[-1].append(value_922)
                                    local_t2p_l415_301f0c8f2d_922 = _roots.bind(_Cell(value_922))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_924 = local_t2p_l415_301f0c8f2d_922.get()
                                    _stmt_stack[-1].append(value_924)
                                    value_925 = _Cell(value_924)
                                    _stmt_stack[-1].append(value_925)
                                    value_926 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_926)
                                    value_927 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_925, value_926)
                                    local_t2p_l416_80449e707c_927 = value_927
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_929 = None
                                    try:
                                        try:
                                            def value_931():
                                                nonlocal local_t2p_l416_80449e707c_927
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_932 = local_t2p_l416_80449e707c_927
                                                            value_933 = value_932 >= 0.0
                                                            value_934 = value_933
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_934:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_935 = local_t2p_l415_301f0c8f2d_922.get()
                                                                    _stmt_stack[-1].append(value_935)
                                                                    value_936 = _Cell(value_935)
                                                                    _stmt_stack[-1].append(value_936)
                                                                    value_937 = local_t2p_l416_80449e707c_927
                                                                    value_938 = _Cell(value_937)
                                                                    _stmt_stack[-1].append(value_938)
                                                                    value_939 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_936, value_938)
                                                                    _stmt_stack[-1].append(value_939)
                                                                    local_t2p_l417_d86c330bbb_939 = value_939
                                                                    _roots.scopes[-1].append(local_t2p_l417_d86c330bbb_939)
                                                                with _roots.heap.statement_context:
                                                                    value_941 = _Cell("constraint")
                                                                    _stmt_stack[-1].append(value_941)
                                                                    value_942 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_942)
                                                                    value_943 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_941, value_942)
                                                                    _stmt_stack[-1].append(value_943)
                                                                    local_t2p_l418_86f5d81ddc_943 = value_943
                                                                    _roots.scopes[-1].append(local_t2p_l418_86f5d81ddc_943)
                                                                with _roots.heap.statement_context:
                                                                    value_945 = local_t2p_l418_86f5d81ddc_943
                                                                    value_946 = _Cell(value_945)
                                                                    _stmt_stack[-1].append(value_946)
                                                                    value_947 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:12802")
                                                                    _stmt_stack[-1].append(value_947)
                                                                    value_948 = _Cell("undeclaredConstraint")
                                                                    _stmt_stack[-1].append(value_948)
                                                                    value_949 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_949)
                                                                    value_950 = _Cell("function undeclaredConstraint(member) {\n    const extra = member.additionalProperties;\n    if (extra === undefined || extra === false || typeof extra !== \"object\" || extra === null)\n        return null;\n    return Object.keys(extra).length ? extra : null;\n}")
                                                                    _stmt_stack[-1].append(value_950)
                                                                    value_951 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_951)
                                                                    value_952 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_952)
                                                                    def value_953():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_953()
                                                                        return _Function(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b, invoke, clone, state._function_code(unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_1b7fe99d5b), (state, ))
                                                                    value_954 = _roots.keep(value_953())
                                                                    value_955 = _Cell(value_954)
                                                                    _stmt_stack[-1].append(value_955)
                                                                    value_956 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_947, value_948, value_949, value_950, value_951, value_952, value_955)
                                                                    _stmt_stack[-1].append(value_956)
                                                                    value_957 = _Cell(value_956)
                                                                    _stmt_stack[-1].append(value_957)
                                                                    value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_958)
                                                                    value_959 = _Cell(value_958)
                                                                    _stmt_stack[-1].append(value_959)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_960 = local_t2p_l417_d86c330bbb_939
                                                                            value_961 = _Cell(value_960)
                                                                            value_962 = _Vector([value_961], 1)
                                                                            local_t2p_l419_2e543eb58d_962 = _roots.bind(_Cell(value_962))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_964 = _roots.keep(local_t2p_l419_2e543eb58d_962)
                                                                        value_965 = value_964
                                                                    value_966 = _Cell(value_965)
                                                                    _stmt_stack[-1].append(value_966)
                                                                    value_967 = _Cell("undeclaredConstraint")
                                                                    _stmt_stack[-1].append(value_967)
                                                                    value_968 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_968)
                                                                    value_969 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_957, value_959, value_966, value_967, value_968)
                                                                    _stmt_stack[-1].append(value_969)
                                                                    value_970 = _Cell(value_969)
                                                                    _stmt_stack[-1].append(value_970)
                                                                    value_971 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_946, value_970)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_972 = local_t2p_l418_86f5d81ddc_943
                                                                            value_973 = _Cell(value_972)
                                                                            _stmt_stack[-1].append(value_973)
                                                                            value_974 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_973)
                                                                            _stmt_stack[-1].append(value_974)
                                                                            local_t2p_l420_2323411c5e_974 = value_974
                                                                            _roots.scopes[-1].append(local_t2p_l420_2323411c5e_974)
                                                                        value_976 = local_t2p_l420_2323411c5e_974
                                                                        value_977 = _Cell(value_976)
                                                                        _stmt_stack[-1].append(value_977)
                                                                        value_978 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_977)
                                                                        if value_978:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_980 = local_t2p_l413_db0194291d_906.get()
                                                                                    _stmt_stack[-1].append(value_980)
                                                                                    value_981 = _Cell(value_980)
                                                                                    _stmt_stack[-1].append(value_981)
                                                                                    value_982 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_981)
                                                                                    _stmt_stack[-1].append(value_982)
                                                                                    local_t2p_l421_8683cd7679_982 = value_982
                                                                                    _roots.scopes[-1].append(local_t2p_l421_8683cd7679_982)
                                                                                with _roots.heap.statement_context:
                                                                                    value_984 = local_t2p_l421_8683cd7679_982
                                                                                    value_985 = _Cell(value_984)
                                                                                    _stmt_stack[-1].append(value_985)
                                                                                    value_986 = "some"
                                                                                    value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_986,))
                                                                                    _stmt_stack[-1].append(value_987)
                                                                                    value_988 = _Cell(value_987)
                                                                                    _stmt_stack[-1].append(value_988)
                                                                                    value_989 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_985, value_988)
                                                                                    _stmt_stack[-1].append(value_989)
                                                                                    local_t2p_l422_e0d8907585_989 = value_989
                                                                                    _roots.scopes[-1].append(local_t2p_l422_e0d8907585_989)
                                                                                with _roots.heap.statement_context:
                                                                                    value_991 = local_t2p_l421_8683cd7679_982
                                                                                    value_992 = _Cell(value_991)
                                                                                    _stmt_stack[-1].append(value_992)
                                                                                    value_993 = local_t2p_l422_e0d8907585_989
                                                                                    value_994 = _Cell(value_993)
                                                                                    _stmt_stack[-1].append(value_994)
                                                                                    value_995 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_992, value_994)
                                                                                    _stmt_stack[-1].append(value_995)
                                                                                    local_t2p_l423_fc274b76e1_995 = value_995
                                                                                    _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_995)
                                                                                value_997 = local_t2p_l423_fc274b76e1_995
                                                                                value_998 = _Cell(value_997)
                                                                                _stmt_stack[-1].append(value_998)
                                                                                value_999 = local_t2p_l421_8683cd7679_982
                                                                                value_1000 = _Cell(value_999)
                                                                                _stmt_stack[-1].append(value_1000)
                                                                                value_1001 = local_t2p_l422_e0d8907585_989
                                                                                value_1002 = _Cell(value_1001)
                                                                                _stmt_stack[-1].append(value_1002)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1003 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_1003)
                                                                                        value_1004 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_1004)
                                                                                        value_1005 = _Cell("(seen) => JSON.stringify(seen) === JSON.stringify(constraint)")
                                                                                        _stmt_stack[-1].append(value_1005)
                                                                                        value_1006 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_1006)
                                                                                        value_1007 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_1007)
                                                                                        value_1008 = local_t2p_l418_86f5d81ddc_943
                                                                                        value_1009 = _Cell(value_1008)
                                                                                        _stmt_stack[-1].append(value_1009)
                                                                                        def value_1010(capture0):
                                                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                                                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                            def clone():
                                                                                                value_1011 = capture0.get()
                                                                                                value_1012 = _Cell(value_1011)
                                                                                                return value_1010(value_1012)
                                                                                            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_ab58d58384), (state, capture0,))
                                                                                        value_1013 = _roots.keep(value_1010(value_1009))
                                                                                        value_1014 = _Cell(value_1013)
                                                                                        _stmt_stack[-1].append(value_1014)
                                                                                        value_1015 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1003, value_1004, value_1005, value_1006, value_1007, value_1014)
                                                                                        _stmt_stack[-1].append(value_1015)
                                                                                        value_1016 = _Cell(value_1015)
                                                                                        _stmt_stack[-1].append(value_1016)
                                                                                        value_1017 = _roots.keep(_Vector([value_1016], 1))
                                                                                        local_t2p_l424_7b20a309d4_1017 = _roots.bind(_Cell(value_1017))
                                                                                    value_1019 = _roots.keep(local_t2p_l424_7b20a309d4_1017)
                                                                                    value_1020 = value_1019
                                                                                value_1021 = _Cell(value_1020)
                                                                                _stmt_stack[-1].append(value_1021)
                                                                                value_1022 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_998, value_1000, value_1002, value_1021)
                                                                                _stmt_stack[-1].append(value_1022)
                                                                                value_1023 = value_1022
                                                                            value_1024 = _Cell(value_1023)
                                                                            _stmt_stack[-1].append(value_1024)
                                                                            value_1025 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1024)
                                                                            value_1026 = not (value_1025)
                                                                            value_1027 = value_1026
                                                                            value_1028 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1027,))
                                                                            _stmt_stack[-1].append(value_1028)
                                                                            value_979 = value_1028
                                                                        else:
                                                                            value_1029 = local_t2p_l420_2323411c5e_974
                                                                            value_979 = value_1029
                                                                        value_1030 = _roots.keep(value_979)
                                                                    value_1031 = _Cell(value_1030)
                                                                    _stmt_stack[-1].append(value_1031)
                                                                    value_1032 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1031)
                                                                    if value_1032:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1033 = local_t2p_l413_db0194291d_906.get()
                                                                                    _stmt_stack[-1].append(value_1033)
                                                                                    value_1034 = _Cell(value_1033)
                                                                                    _stmt_stack[-1].append(value_1034)
                                                                                    value_1035 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1034)
                                                                                    _stmt_stack[-1].append(value_1035)
                                                                                    local_t2p_l425_ecf64a3b95_1035 = value_1035
                                                                                    _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_1035)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1037 = local_t2p_l425_ecf64a3b95_1035
                                                                                    value_1038 = _Cell(value_1037)
                                                                                    _stmt_stack[-1].append(value_1038)
                                                                                    value_1039 = "push"
                                                                                    value_1040 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1039,))
                                                                                    _stmt_stack[-1].append(value_1040)
                                                                                    value_1041 = _Cell(value_1040)
                                                                                    _stmt_stack[-1].append(value_1041)
                                                                                    value_1042 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1038, value_1041)
                                                                                    _stmt_stack[-1].append(value_1042)
                                                                                    local_t2p_l426_7af04a8f4d_1042 = value_1042
                                                                                    _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_1042)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1044 = local_t2p_l425_ecf64a3b95_1035
                                                                                    value_1045 = _Cell(value_1044)
                                                                                    _stmt_stack[-1].append(value_1045)
                                                                                    value_1046 = local_t2p_l426_7af04a8f4d_1042
                                                                                    value_1047 = _Cell(value_1046)
                                                                                    _stmt_stack[-1].append(value_1047)
                                                                                    value_1048 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1045, value_1047)
                                                                                    _stmt_stack[-1].append(value_1048)
                                                                                    local_t2p_l427_7597dba74e_1048 = value_1048
                                                                                    _roots.scopes[-1].append(local_t2p_l427_7597dba74e_1048)
                                                                                value_1050 = local_t2p_l427_7597dba74e_1048
                                                                                value_1051 = _Cell(value_1050)
                                                                                _stmt_stack[-1].append(value_1051)
                                                                                value_1052 = local_t2p_l425_ecf64a3b95_1035
                                                                                value_1053 = _Cell(value_1052)
                                                                                _stmt_stack[-1].append(value_1053)
                                                                                value_1054 = local_t2p_l426_7af04a8f4d_1042
                                                                                value_1055 = _Cell(value_1054)
                                                                                _stmt_stack[-1].append(value_1055)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1056 = local_t2p_l418_86f5d81ddc_943
                                                                                        value_1057 = _Cell(value_1056)
                                                                                        _stmt_stack[-1].append(value_1057)
                                                                                        value_1058 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1057)
                                                                                        _stmt_stack[-1].append(value_1058)
                                                                                        value_1059 = _Cell(value_1058)
                                                                                        _stmt_stack[-1].append(value_1059)
                                                                                        value_1060 = _roots.keep(_Vector([value_1059], 1))
                                                                                        local_t2p_l428_bb839307d8_1060 = _roots.bind(_Cell(value_1060))
                                                                                    value_1062 = _roots.keep(local_t2p_l428_bb839307d8_1060)
                                                                                    value_1063 = value_1062
                                                                                value_1064 = _Cell(value_1063)
                                                                                _stmt_stack[-1].append(value_1064)
                                                                                value_1065 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1051, value_1053, value_1055, value_1064)
                                                                                _stmt_stack[-1].append(value_1065)
                                                                                value_1066 = value_1065
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_1067 = local_t2p_l415_301f0c8f2d_922.get()
                                                                _stmt_stack[-1].append(value_1067)
                                                                value_1068 = _Cell(value_1067)
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = local_t2p_l416_80449e707c_927
                                                                value_1070 = value_1069 + 1.0
                                                                value_1071 = _Cell(value_1070)
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1068, value_1071)
                                                                local_t2p_l416_80449e707c_927 = value_1072
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_931()
                                        except _Thrown as value_930:
                                            if value_930.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l429_566fb868c4_1072 = _roots.bind(_Cell(value_930.value))
                                                    with _roots.heap.statement_context:
                                                        value_1074 = None
                                                        try:
                                                            try:
                                                                def value_1076():
                                                                    nonlocal local_t2p_l416_80449e707c_927
                                                                    with _roots.heap.statement_context:
                                                                        value_1077 = local_t2p_l415_301f0c8f2d_922.get()
                                                                        _stmt_stack[-1].append(value_1077)
                                                                        value_1078 = _Cell(value_1077)
                                                                        _stmt_stack[-1].append(value_1078)
                                                                        value_1079 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1078)
                                                                value_1076()
                                                            except _Thrown as value_1075:
                                                                if value_1075.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l430_688a88d892_1079 = _roots.bind(_Cell(value_1075.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_1075:
                                                            value_1074 = value_1075
                                                        if not isinstance(value_1074, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_1074):
                                                                    pass
                                                            except BaseException as value_1075:
                                                                value_1074 = value_1075
                                                        if value_1074 is not None:
                                                            raise value_1074
                                                    with _roots.heap.statement_context:
                                                        value_1081 = local_t2p_l429_566fb868c4_1072.get()
                                                        _stmt_stack[-1].append(value_1081)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_1081, True)
                                            else:
                                                raise
                                    except BaseException as value_930:
                                        value_929 = value_930
                                    if not isinstance(value_929, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_929):
                                                def value_1082():
                                                    nonlocal local_t2p_l416_80449e707c_927
                                                    with _roots.heap.statement_context:
                                                        value_1083 = local_t2p_l415_301f0c8f2d_922.get()
                                                        _stmt_stack[-1].append(value_1083)
                                                        value_1084 = _Cell(value_1083)
                                                        _stmt_stack[-1].append(value_1084)
                                                        value_1085 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1084)
                                                value_1082()
                                        except BaseException as value_930:
                                            value_929 = value_930
                                    if value_929 is not None:
                                        raise value_929
                        with _roots.heap.statement_context:
                            value_1086 = local_t2p_l413_db0194291d_906.get()
                            _stmt_stack[-1].append(value_1086)
                            value_1087 = _Cell(value_1086)
                            _stmt_stack[-1].append(value_1087)
                            value_1088 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1087)
                            _stmt_stack[-1].append(value_1088)
                            value_1089 = _Cell(value_1088)
                            _stmt_stack[-1].append(value_1089)
                            value_1090 = _Cell("length")
                            _stmt_stack[-1].append(value_1090)
                            value_1091 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1089, value_1090)
                            _stmt_stack[-1].append(value_1091)
                            value_1092 = _Cell(value_1091)
                            _stmt_stack[-1].append(value_1092)
                            value_1093 = 1.0
                            value_1094 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1093,))
                            _stmt_stack[-1].append(value_1094)
                            value_1095 = _Cell(value_1094)
                            _stmt_stack[-1].append(value_1095)
                            value_1096 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1092, value_1095)
                            value_1097 = value_1096
                            value_1098 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1097,))
                            _stmt_stack[-1].append(value_1098)
                            value_1099 = _Cell(value_1098)
                            _stmt_stack[-1].append(value_1099)
                            value_1100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1099)
                            if value_1100:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1101 = local_t2p_l332_2e8e5cea2c_19.get()
                                            _stmt_stack[-1].append(value_1101)
                                            value_1102 = _Cell(value_1101)
                                            _stmt_stack[-1].append(value_1102)
                                            value_1103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1102)
                                            _stmt_stack[-1].append(value_1103)
                                            local_t2p_l431_a3c7a6ae7b_1103 = _roots.bind(_Cell(value_1103))
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_1105 = "additionalProperties"
                                            value_1106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1105,))
                                            local_t2p_l432_a407c87dff_1106 = _roots.bind(_Cell(value_1106))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_1108():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1109 = local_t2p_l413_db0194291d_906.get()
                                                    _stmt_stack[-1].append(value_1109)
                                                    value_1110 = _Cell(value_1109)
                                                    _stmt_stack[-1].append(value_1110)
                                                    value_1111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1110)
                                                    _stmt_stack[-1].append(value_1111)
                                                    value_1112 = _Cell(value_1111)
                                                    _stmt_stack[-1].append(value_1112)
                                                    value_1113 = 0.0
                                                    value_1114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1113,))
                                                    _stmt_stack[-1].append(value_1114)
                                                    value_1115 = _Cell(value_1114)
                                                    _stmt_stack[-1].append(value_1115)
                                                    value_1116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1112, value_1115)
                                                    _stmt_stack[-1].append(value_1116)
                                                    local_t2p_l433_9754cc4ce1_1116 = value_1116
                                                    _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_1116)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_1118 = local_t2p_l431_a3c7a6ae7b_1103.get()
                                                    _stmt_stack[-1].append(value_1118)
                                                    value_1119 = _Cell(value_1118)
                                                    _stmt_stack[-1].append(value_1119)
                                                    value_1120 = local_t2p_l432_a407c87dff_1106.get()
                                                    _stmt_stack[-1].append(value_1120)
                                                    value_1121 = _Cell(value_1120)
                                                    _stmt_stack[-1].append(value_1121)
                                                    value_1122 = local_t2p_l433_9754cc4ce1_1116
                                                    value_1123 = _Cell(value_1122)
                                                    _stmt_stack[-1].append(value_1123)
                                                    value_1124 = _Cell(True)
                                                    _stmt_stack[-1].append(value_1124)
                                                    value_1125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1119, value_1121, value_1123, value_1124)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1126 = local_t2p_l433_9754cc4ce1_1116
                                                value_1127 = value_1126
                                            return value_1127
                                        value_1128 = _roots.keep(value_1108())
                                        value_1129 = value_1128
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.statement_context:
                                    value_1130 = local_t2p_l413_db0194291d_906.get()
                                    _stmt_stack[-1].append(value_1130)
                                    value_1131 = _Cell(value_1130)
                                    _stmt_stack[-1].append(value_1131)
                                    value_1132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1131)
                                    _stmt_stack[-1].append(value_1132)
                                    value_1133 = _Cell(value_1132)
                                    _stmt_stack[-1].append(value_1133)
                                    value_1134 = _Cell("length")
                                    _stmt_stack[-1].append(value_1134)
                                    value_1135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1133, value_1134)
                                    _stmt_stack[-1].append(value_1135)
                                    value_1136 = _Cell(value_1135)
                                    _stmt_stack[-1].append(value_1136)
                                    value_1137 = 1.0
                                    value_1138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1137,))
                                    _stmt_stack[-1].append(value_1138)
                                    value_1139 = _Cell(value_1138)
                                    _stmt_stack[-1].append(value_1139)
                                    value_1140 = _Cell("Gt")
                                    _stmt_stack[-1].append(value_1140)
                                    value_1141 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1136, value_1139, value_1140)
                                    value_1142 = value_1141
                                    value_1143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1142,))
                                    _stmt_stack[-1].append(value_1143)
                                    value_1144 = _Cell(value_1143)
                                    _stmt_stack[-1].append(value_1144)
                                    value_1145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1144)
                                    if value_1145:
                                        def value_1146():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1147 = local_t2p_l332_2e8e5cea2c_19.get()
                                                        _stmt_stack[-1].append(value_1147)
                                                        value_1148 = _Cell(value_1147)
                                                        _stmt_stack[-1].append(value_1148)
                                                        value_1149 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1148)
                                                        _stmt_stack[-1].append(value_1149)
                                                        local_t2p_l434_82ee72bd7a_1149 = value_1149
                                                        _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_1149)
                                                    try:
                                                        value_1151 = "additionalProperties"
                                                        value_1152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1151,))
                                                        local_t2p_l435_db9aa165d2_1152 = value_1152
                                                        _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_1152)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1154 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_1154)
                                                                    local_t2p_l436_f9299e6a57_1154 = value_1154
                                                                    _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_1154)
                                                                with _roots.heap.statement_context:
                                                                    value_1156 = local_t2p_l436_f9299e6a57_1154
                                                                    value_1157 = _Cell(value_1156)
                                                                    _stmt_stack[-1].append(value_1157)
                                                                    value_1158 = _Cell("allOf")
                                                                    _stmt_stack[-1].append(value_1158)
                                                                    value_1159 = local_t2p_l413_db0194291d_906.get()
                                                                    _stmt_stack[-1].append(value_1159)
                                                                    value_1160 = _Cell(value_1159)
                                                                    _stmt_stack[-1].append(value_1160)
                                                                    value_1161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1160)
                                                                    _stmt_stack[-1].append(value_1161)
                                                                    value_1162 = _Cell(value_1161)
                                                                    _stmt_stack[-1].append(value_1162)
                                                                    value_1163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1157, value_1158, value_1162)
                                                                value_1164 = local_t2p_l436_f9299e6a57_1154
                                                                value_1165 = value_1164
                                                            local_t2p_l437_889804e607_1165 = value_1165
                                                            _roots.scopes[-1].append(local_t2p_l437_889804e607_1165)
                                                        with _roots.heap.statement_context:
                                                            value_1167 = local_t2p_l434_82ee72bd7a_1149
                                                            value_1168 = _Cell(value_1167)
                                                            _stmt_stack[-1].append(value_1168)
                                                            value_1169 = local_t2p_l435_db9aa165d2_1152
                                                            value_1170 = _Cell(value_1169)
                                                            _stmt_stack[-1].append(value_1170)
                                                            value_1171 = local_t2p_l437_889804e607_1165
                                                            value_1172 = _Cell(value_1171)
                                                            _stmt_stack[-1].append(value_1172)
                                                            value_1173 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1173)
                                                            value_1174 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1168, value_1170, value_1172, value_1173)
                                                        value_1175 = local_t2p_l437_889804e607_1165
                                                        value_1176 = value_1175
                                                    value_1177 = _roots.keep(value_1176)
                                        value_1146()
                                    else:
                                        pass
            _stmt_stack.append([])
            try:
                value_1178 = local_t2p_l332_2e8e5cea2c_19.get()
                _stmt_stack[-1].append(value_1178)
                value_1179 = _Cell(value_1178)
                _stmt_stack[-1].append(value_1179)
                value_1180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1179)
                _stmt_stack[-1].append(value_1180)
                raise _Return(value_1180)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1181)
                raise _Return(value_1181)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9(state, local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, local_t2p_l881_b4a7eb71be_2, local_t2p_l882_9d551eadc5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9, unit_316a08267009, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_3 as unit_316a08267009
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e29b9ca5a9 = True
    with state._heap.frame(state, (local_t2p_l879_00509f165a_0, local_t2p_l880_52670afae0_1, local_t2p_l881_b4a7eb71be_2, local_t2p_l882_9d551eadc5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l882_9d551eadc5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l879_00509f165a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l880_52670afae0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l882_9d551eadc5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_316a08267009.fn____npm_cache_packages_e149b34141797f1bdf_ce024ea04b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1, local_t2p_l1073_d3f4cd62d8_2, local_t2p_l1074_a84142884e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, unit_32323df03657, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980 = True
    with state._heap.frame(state, (local_t2p_l1071_f0f9021633_0, local_t2p_l1072_381d99d455_1, local_t2p_l1073_d3f4cd62d8_2, local_t2p_l1074_a84142884e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1072_381d99d455_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1074_a84142884e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1071_f0f9021633_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1074_a84142884e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_8ba0d72fe5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58(state, local_t2p_l1109_d7d3661532_0, local_t2p_l1110_fb1984120f_1, local_t2p_l1111_d7942d751b_2, local_t2p_l1112_37cf3d75dc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58, unit_b4498f1e517c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58:
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3aff6f6c58 = True
    with state._heap.frame(state, (local_t2p_l1109_d7d3661532_0, local_t2p_l1110_fb1984120f_1, local_t2p_l1111_d7942d751b_2, local_t2p_l1112_37cf3d75dc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1112_37cf3d75dc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1109_d7d3661532_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1110_fb1984120f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1112_37cf3d75dc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1112_37cf3d75dc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_43b8cb20b5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4880293f98(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4880293f98"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4880293f98 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("FOLDABLE_KEYS")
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
