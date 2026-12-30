# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578 = False
def fn____npm_cache_packages_e149b34141797f1bdf_885c764578(state, local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_885c764578"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578, unit_12834f974dd7, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_53c53f76f3c5, unit_704840b5a92e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_6 as unit_12834f974dd7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_c as unit_53c53f76f3c5
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_d as unit_704840b5a92e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_885c764578 = True
    with state._heap.frame(state, (local_t2p_l42_cf6373f4d7_0, local_t2p_l43_afdf41e8b9_1, local_t2p_l44_98e87f3811_2, local_t2p_l45_43479e4ff3_3, local_t2p_l46_1d7e83e9bb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l46_1d7e83e9bb_4.get()
                        local_t2p_l47_e24738c294_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l47_e24738c294_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = _Cell("")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(1.0)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell("(issue) => issue.message")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(False)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(True)
                        _stmt_stack[-1].append(value_16)
                        def value_17():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_17()
                            return _Function(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c, invoke, clone, state._function_code(unit_704840b5a92e.fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c), (state, ))
                        value_18 = _roots.keep(value_17())
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_12, value_13, value_14, value_15, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_11 = value_20
                    else:
                        value_21 = local_t2p_l47_e24738c294_6
                        value_11 = value_21
                    value_22 = _roots.keep(value_11)
                local_t2p_l48_6e13c3f6c3_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("fieldErrors")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l49_dfa465f779_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("formErrors")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l50_a93244f920_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l49_dfa465f779_26.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l51_495981ac44_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l51_495981ac44_34
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = local_t2p_l50_a93244f920_30.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    try:
                        value_42 = _Vector([], 0)
                        local_t2p_l52_4223434bf1_42 = _roots.bind(_Cell(value_42))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l52_4223434bf1_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_48)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_50 = local_t2p_l45_43479e4ff3_3.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("issues")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l53_5fc9cb59f5_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l53_5fc9cb59f5_55.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(0.0)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_58, value_59)
                        local_t2p_l54_0591951947_60 = value_60
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_64 = local_t2p_l54_0591951947_60
                                            value_65 = value_64 >= 0.0
                                            value_66 = value_65
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_66:
                                            break
                                        try:
                                            def value_67():
                                                nonlocal local_t2p_l54_0591951947_60
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_68 = local_t2p_l53_5fc9cb59f5_55.get()
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = _Cell(value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = local_t2p_l54_0591951947_60
                                                        value_71 = _Cell(value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_69, value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        local_t2p_l55_88de113ff7_72 = value_72
                                                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_72)
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l55_88de113ff7_72
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = _Cell("path")
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = _Cell("length")
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = 0.0
                                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = _Cell("Gt")
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_81, value_84, value_85)
                                                        value_87 = value_86
                                                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                                                        _stmt_stack[-1].append(value_88)
                                                        value_89 = _Cell(value_88)
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                                                        if value_90:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_91 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:2859")
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = _Cell("node")
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = _Cell(3.0)
                                                                        _stmt_stack[-1].append(value_93)
                                                                        value_94 = _Cell("function node(obj, key, make) {\n    if (!Object.prototype.hasOwnProperty.call(obj, key)) {\n        if (key === \"__proto__\") {\n            Object.defineProperty(obj, key, { value: make(), writable: true, enumerable: true, configurable: true });\n        }\n        else {\n            obj[key] = make();\n        }\n    }\n    return obj[key];\n}")
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        def value_97():
                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                return unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                            def clone():
                                                                                return value_97()
                                                                            return _Function(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24, invoke, clone, state._function_code(unit_12834f974dd7.fn____npm_cache_packages_e149b34141797f1bdf_72ee9abe24), (state, ))
                                                                        value_98 = _roots.keep(value_97())
                                                                        value_99 = _Cell(value_98)
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_91, value_92, value_93, value_94, value_95, value_96, value_99)
                                                                        _stmt_stack[-1].append(value_100)
                                                                        value_101 = _Cell(value_100)
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_102)
                                                                        value_103 = _Cell(value_102)
                                                                        _stmt_stack[-1].append(value_103)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_104 = local_t2p_l49_dfa465f779_26.get()
                                                                                _stmt_stack[-1].append(value_104)
                                                                                value_105 = _Cell(value_104)
                                                                                _stmt_stack[-1].append(value_105)
                                                                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                                                                _stmt_stack[-1].append(value_106)
                                                                                value_107 = _Cell(value_106)
                                                                                _stmt_stack[-1].append(value_107)
                                                                                value_108 = local_t2p_l55_88de113ff7_72
                                                                                value_109 = _Cell(value_108)
                                                                                _stmt_stack[-1].append(value_109)
                                                                                value_110 = _Cell("path")
                                                                                _stmt_stack[-1].append(value_110)
                                                                                value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                                                                                _stmt_stack[-1].append(value_111)
                                                                                value_112 = _Cell(value_111)
                                                                                _stmt_stack[-1].append(value_112)
                                                                                value_113 = 0.0
                                                                                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_113,))
                                                                                _stmt_stack[-1].append(value_114)
                                                                                value_115 = _Cell(value_114)
                                                                                _stmt_stack[-1].append(value_115)
                                                                                value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_112, value_115)
                                                                                _stmt_stack[-1].append(value_116)
                                                                                value_117 = _Cell(value_116)
                                                                                _stmt_stack[-1].append(value_117)
                                                                                value_118 = _Cell("")
                                                                                _stmt_stack[-1].append(value_118)
                                                                                value_119 = _Cell(0.0)
                                                                                _stmt_stack[-1].append(value_119)
                                                                                value_120 = _Cell("() => []")
                                                                                _stmt_stack[-1].append(value_120)
                                                                                value_121 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_121)
                                                                                value_122 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_122)
                                                                                def value_123():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_123()
                                                                                    return _Function(unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9, invoke, clone, state._function_code(unit_53c53f76f3c5.fn____npm_cache_packages_e149b34141797f1bdf_3f78ec3af9), (state, ))
                                                                                value_124 = _roots.keep(value_123())
                                                                                value_125 = _Cell(value_124)
                                                                                _stmt_stack[-1].append(value_125)
                                                                                value_126 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_118, value_119, value_120, value_121, value_122, value_125)
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = _Cell(value_126)
                                                                                _stmt_stack[-1].append(value_127)
                                                                                value_128 = _roots.keep(_Vector([value_107, value_117, value_127], 3))
                                                                                local_t2p_l56_3eec12e389_128 = _roots.bind(_Cell(value_128))
                                                                            value_130 = _roots.keep(local_t2p_l56_3eec12e389_128)
                                                                            value_131 = value_130
                                                                        value_132 = _Cell(value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = _Cell("node")
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_101, value_103, value_132, value_133, value_134)
                                                                        _stmt_stack[-1].append(value_135)
                                                                        local_t2p_l57_b6d032597d_135 = value_135
                                                                        _roots.scopes[-1].append(local_t2p_l57_b6d032597d_135)
                                                                    with _roots.heap.statement_context:
                                                                        value_137 = local_t2p_l57_b6d032597d_135
                                                                        value_138 = _Cell(value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = "push"
                                                                        value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_138, value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        local_t2p_l58_6c79e4146d_142 = value_142
                                                                        _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_142)
                                                                    with _roots.heap.statement_context:
                                                                        value_144 = local_t2p_l57_b6d032597d_135
                                                                        value_145 = _Cell(value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = local_t2p_l58_6c79e4146d_142
                                                                        value_147 = _Cell(value_146)
                                                                        _stmt_stack[-1].append(value_147)
                                                                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_145, value_147)
                                                                        _stmt_stack[-1].append(value_148)
                                                                        local_t2p_l59_1390630493_148 = value_148
                                                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_148)
                                                                    value_150 = local_t2p_l59_1390630493_148
                                                                    value_151 = _Cell(value_150)
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = local_t2p_l57_b6d032597d_135
                                                                    value_153 = _Cell(value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = local_t2p_l58_6c79e4146d_142
                                                                    value_155 = _Cell(value_154)
                                                                    _stmt_stack[-1].append(value_155)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_156 = local_t2p_l48_6e13c3f6c3_22.get()
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = _Cell(value_158)
                                                                            _stmt_stack[-1].append(value_159)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_160 = local_t2p_l55_88de113ff7_72
                                                                                    value_161 = _Cell(value_160)
                                                                                    value_162 = _Vector([value_161], 1)
                                                                                    local_t2p_l60_9f8a8b22eb_162 = _roots.bind(_Cell(value_162))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_164 = _roots.keep(local_t2p_l60_9f8a8b22eb_162)
                                                                                value_165 = value_164
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = _Cell("mapper")
                                                                            _stmt_stack[-1].append(value_167)
                                                                            value_168 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_168)
                                                                            value_169 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_157, value_159, value_166, value_167, value_168)
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = _Cell(value_169)
                                                                            _stmt_stack[-1].append(value_170)
                                                                            value_171 = _roots.keep(_Vector([value_170], 1))
                                                                            local_t2p_l61_2f58a2b6a6_171 = _roots.bind(_Cell(value_171))
                                                                        value_173 = _roots.keep(local_t2p_l61_2f58a2b6a6_171)
                                                                        value_174 = value_173
                                                                    value_175 = _Cell(value_174)
                                                                    _stmt_stack[-1].append(value_175)
                                                                    value_176 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_151, value_153, value_155, value_175)
                                                                    _stmt_stack[-1].append(value_176)
                                                                    value_177 = value_176
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_178 = local_t2p_l50_a93244f920_30.get()
                                                                        _stmt_stack[-1].append(value_178)
                                                                        value_179 = _Cell(value_178)
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        local_t2p_l62_b3013a9588_180 = value_180
                                                                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_180)
                                                                    with _roots.heap.statement_context:
                                                                        value_182 = local_t2p_l62_b3013a9588_180
                                                                        value_183 = _Cell(value_182)
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = "push"
                                                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                                                                        _stmt_stack[-1].append(value_185)
                                                                        value_186 = _Cell(value_185)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_183, value_186)
                                                                        _stmt_stack[-1].append(value_187)
                                                                        local_t2p_l63_db453540ac_187 = value_187
                                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_187)
                                                                    with _roots.heap.statement_context:
                                                                        value_189 = local_t2p_l62_b3013a9588_180
                                                                        value_190 = _Cell(value_189)
                                                                        _stmt_stack[-1].append(value_190)
                                                                        value_191 = local_t2p_l63_db453540ac_187
                                                                        value_192 = _Cell(value_191)
                                                                        _stmt_stack[-1].append(value_192)
                                                                        value_193 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_190, value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        local_t2p_l64_adcd6ff785_193 = value_193
                                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_193)
                                                                    value_195 = local_t2p_l64_adcd6ff785_193
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = local_t2p_l62_b3013a9588_180
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = local_t2p_l63_db453540ac_187
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_201 = local_t2p_l48_6e13c3f6c3_22.get()
                                                                            _stmt_stack[-1].append(value_201)
                                                                            value_202 = _Cell(value_201)
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = _Cell(value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_205 = local_t2p_l55_88de113ff7_72
                                                                                    value_206 = _Cell(value_205)
                                                                                    value_207 = _Vector([value_206], 1)
                                                                                    local_t2p_l65_f9c133897b_207 = _roots.bind(_Cell(value_207))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_209 = _roots.keep(local_t2p_l65_f9c133897b_207)
                                                                                value_210 = value_209
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell("mapper")
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_202, value_204, value_211, value_212, value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            value_216 = _roots.keep(_Vector([value_215], 1))
                                                                            local_t2p_l66_5e235f308e_216 = _roots.bind(_Cell(value_216))
                                                                        value_218 = _roots.keep(local_t2p_l66_5e235f308e_216)
                                                                        value_219 = value_218
                                                                    value_220 = _Cell(value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_196, value_198, value_200, value_220)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = value_221
                                            value_67()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_223():
                                                nonlocal local_t2p_l54_0591951947_60
                                                _stmt_stack.append([])
                                                try:
                                                    value_224 = local_t2p_l53_5fc9cb59f5_55.get()
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _Cell(value_224)
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = local_t2p_l54_0591951947_60
                                                    value_227 = value_226 + 1.0
                                                    value_228 = _Cell(value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_225, value_228)
                                                    local_t2p_l54_0591951947_60 = value_229
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_223()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_63:
                                if value_63.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l67_c324e1f797_229 = _roots.bind(_Cell(value_63.value))
                                        with _roots.heap.statement_context:
                                            value_231 = None
                                            try:
                                                try:
                                                    def value_233():
                                                        nonlocal local_t2p_l54_0591951947_60
                                                        with _roots.heap.statement_context:
                                                            value_234 = local_t2p_l53_5fc9cb59f5_55.get()
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_235)
                                                    value_233()
                                                except _Thrown as value_232:
                                                    if value_232.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l68_7c1e8a52bd_236 = _roots.bind(_Cell(value_232.value))
                                                    else:
                                                        raise
                                            except BaseException as value_232:
                                                value_231 = value_232
                                            if not isinstance(value_231, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_231):
                                                        pass
                                                except BaseException as value_232:
                                                    value_231 = value_232
                                            if value_231 is not None:
                                                raise value_231
                                        _stmt_stack.append([])
                                        try:
                                            value_238 = local_t2p_l67_c324e1f797_229.get()
                                            _stmt_stack[-1].append(value_238)
                                            raise _Thrown("_exception_e18b50ad06c684", value_238, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_63:
                            value_62 = value_63
                        if not isinstance(value_62, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_62):
                                    _stmt_stack.append([])
                                    try:
                                        value_239 = local_t2p_l53_5fc9cb59f5_55.get()
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_240)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_63:
                                value_62 = value_63
                        if value_62 is not None:
                            raise value_62
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_242 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l69_b7c6e616fa_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_242)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_244 = local_t2p_l69_b7c6e616fa_242
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell("formErrors")
                        _stmt_stack[-1].append(value_246)
                        value_247 = local_t2p_l50_a93244f920_30.get()
                        _stmt_stack[-1].append(value_247)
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
                        value_252 = local_t2p_l69_b7c6e616fa_242
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell("fieldErrors")
                        _stmt_stack[-1].append(value_254)
                        value_255 = local_t2p_l49_dfa465f779_26.get()
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_253, value_254, value_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_260 = local_t2p_l69_b7c6e616fa_242
                    value_261 = value_260
                raise _Return(value_261)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_262)
                raise _Return(value_262)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8(state, local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8, unit_232313f05355, unit_3ba0cc875d5f, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff3010f9b8 = True
    with state._heap.frame(state, (local_t2p_l148_6d4368a803_0, local_t2p_l149_a3697c3e83_1, local_t2p_l150_e87f8ce08f_2, local_t2p_l151_9fc4f6207a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("lines")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l152_3241db987f_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("issues")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l153_32630c5be0_11 = value_11
                _roots.scopes[-1].append(local_t2p_l153_32630c5be0_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l152_3241db987f_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l154_d6377fcd0c_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l154_d6377fcd0c_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l153_32630c5be0_11
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l155_a896252f35_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = _roots.keep(local_t2p_l155_a896252f35_25)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l151_9fc4f6207a_3.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("issues")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_28, value_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = _roots.keep(local_t2p_l155_a896252f35_25)
                            value_36 = value_35
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l156_cfe87aebb9_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l156_cfe87aebb9_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "sort"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l157_50fb04dc1b_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l156_cfe87aebb9_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l157_50fb04dc1b_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l158_d72a5b5a82_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l158_d72a5b5a82_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l156_cfe87aebb9_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l157_50fb04dc1b_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_59 = _Cell("")
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(2.0)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("(a, b) => (a.path ?? []).length - (b.path ?? []).length")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(True)
                            _stmt_stack[-1].append(value_63)
                            def value_64():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_64()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9), (state, ))
                            value_65 = _roots.keep(value_64())
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_59, value_60, value_61, value_62, value_63, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _roots.keep(_Vector([value_68], 1))
                            local_t2p_l159_6525af1b89_69 = _roots.bind(_Cell(value_69))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_71 = _roots.keep(local_t2p_l159_6525af1b89_69)
                        value_72 = value_71
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = value_74
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_76)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = local_t2p_l153_32630c5be0_11
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l160_dba3228c45_82 = _roots.bind(_Cell(value_82))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l160_dba3228c45_82.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(0.0)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_85, value_86)
                        local_t2p_l161_56399994a4_87 = value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_91 = local_t2p_l161_56399994a4_87
                                            value_92 = value_91 >= 0.0
                                            value_93 = value_92
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_93:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l161_56399994a4_87
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l160_dba3228c45_82.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = local_t2p_l161_56399994a4_87
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_96, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        local_t2p_l162_8080691cd2_99 = value_99
                                                        _roots.scopes[-1].append(local_t2p_l162_8080691cd2_99)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_101 = local_t2p_l152_3241db987f_7.get()
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = _Cell(value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                                                _stmt_stack[-1].append(value_103)
                                                                local_t2p_l163_2b47db7f96_103 = value_103
                                                                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_103)
                                                            with _roots.heap.statement_context:
                                                                value_105 = local_t2p_l163_2b47db7f96_103
                                                                value_106 = _Cell(value_105)
                                                                _stmt_stack[-1].append(value_106)
                                                                value_107 = "push"
                                                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                                                _stmt_stack[-1].append(value_108)
                                                                value_109 = _Cell(value_108)
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                local_t2p_l164_eedf7b2887_110 = value_110
                                                                _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_110)
                                                            with _roots.heap.statement_context:
                                                                value_112 = local_t2p_l163_2b47db7f96_103
                                                                value_113 = _Cell(value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = local_t2p_l164_eedf7b2887_110
                                                                value_115 = _Cell(value_114)
                                                                _stmt_stack[-1].append(value_115)
                                                                value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                                                                _stmt_stack[-1].append(value_116)
                                                                local_t2p_l165_e9f40e69ab_116 = value_116
                                                                _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_116)
                                                            value_118 = local_t2p_l165_e9f40e69ab_116
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = local_t2p_l163_2b47db7f96_103
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = local_t2p_l164_eedf7b2887_110
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_124 = "✖ "
                                                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = _Cell(value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = local_t2p_l162_8080691cd2_99
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = _Cell("message")
                                                                    _stmt_stack[-1].append(value_129)
                                                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = _Cell(value_130)
                                                                    _stmt_stack[-1].append(value_131)
                                                                    value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_131)
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = _Cell(value_132)
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = ""
                                                                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = _Cell(value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_133, value_136)
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = _Cell(value_137)
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = _Cell(value_139)
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = _roots.keep(_Vector([value_140], 1))
                                                                    local_t2p_l166_17780fbaaa_141 = _roots.bind(_Cell(value_141))
                                                                value_143 = _roots.keep(local_t2p_l166_17780fbaaa_141)
                                                                value_144 = value_143
                                                            value_145 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_145)
                                                            _stmt_stack[-1].append(value_146)
                                                            value_147 = value_146
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_148 = local_t2p_l162_8080691cd2_99
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell("path")
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                local_t2p_l167_539316a31d_151 = value_151
                                                                _roots.scopes[-1].append(local_t2p_l167_539316a31d_151)
                                                            value_153 = local_t2p_l167_539316a31d_151
                                                            value_154 = value_153.tag
                                                            value_155 = value_154 == 0
                                                            value_156 = value_155
                                                            if not value_155:
                                                                value_157 = local_t2p_l167_539316a31d_151
                                                                value_158 = value_157.tag
                                                                value_159 = value_158 == 1
                                                                value_156 = value_159
                                                            if value_156:
                                                                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_161)
                                                                value_160 = value_161
                                                            else:
                                                                value_162 = local_t2p_l167_539316a31d_151
                                                                value_163 = _Cell(value_162)
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _Cell("length")
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_163, value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_160 = value_165
                                                            value_166 = _roots.keep(value_160)
                                                        value_167 = _Cell(value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_167)
                                                        if value_168:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_169 = local_t2p_l152_3241db987f_7.get()
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = _Cell(value_169)
                                                                        _stmt_stack[-1].append(value_170)
                                                                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                                                                        _stmt_stack[-1].append(value_171)
                                                                        local_t2p_l168_b0cb593167_171 = value_171
                                                                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_171)
                                                                    with _roots.heap.statement_context:
                                                                        value_173 = local_t2p_l168_b0cb593167_171
                                                                        value_174 = _Cell(value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        value_175 = "push"
                                                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                                                        _stmt_stack[-1].append(value_176)
                                                                        value_177 = _Cell(value_176)
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_174, value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        local_t2p_l169_cfb1510321_178 = value_178
                                                                        _roots.scopes[-1].append(local_t2p_l169_cfb1510321_178)
                                                                    with _roots.heap.statement_context:
                                                                        value_180 = local_t2p_l168_b0cb593167_171
                                                                        value_181 = _Cell(value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        value_182 = local_t2p_l169_cfb1510321_178
                                                                        value_183 = _Cell(value_182)
                                                                        _stmt_stack[-1].append(value_183)
                                                                        value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_181, value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        local_t2p_l170_ee05324780_184 = value_184
                                                                        _roots.scopes[-1].append(local_t2p_l170_ee05324780_184)
                                                                    value_186 = local_t2p_l170_ee05324780_184
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = local_t2p_l168_b0cb593167_171
                                                                    value_189 = _Cell(value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = local_t2p_l169_cfb1510321_178
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_192 = "  → at "
                                                                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                                                            _stmt_stack[-1].append(value_193)
                                                                            value_194 = _Cell(value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:9851")
                                                                            _stmt_stack[-1].append(value_195)
                                                                            value_196 = _Cell("toDotPath")
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = _Cell("function toDotPath(_path) {\n    const segs = [];\n    const path = _path.map((seg) => (typeof seg === \"object\" ? seg.key : seg));\n    for (const seg of path) {\n        if (typeof seg === \"number\")\n            segs.push(`[${seg}]`);\n        else if (typeof seg === \"symbol\")\n            segs.push(`[${JSON.stringify(String(seg))}]`);\n        else if (/[^\\w$]/.test(seg))\n            segs.push(`[${JSON.stringify(seg)}]`);\n        else {\n            if (segs.length)\n                segs.push(\".\");\n            segs.push(seg);\n        }\n    }\n    return segs.join(\"\");\n}")
                                                                            _stmt_stack[-1].append(value_198)
                                                                            value_199 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_200)
                                                                            def value_201():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_201()
                                                                                return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_bb1fcfe739), (state, ))
                                                                            value_202 = _roots.keep(value_201())
                                                                            value_203 = _Cell(value_202)
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_195, value_196, value_197, value_198, value_199, value_200, value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_208 = local_t2p_l162_8080691cd2_99
                                                                                    value_209 = _Cell(value_208)
                                                                                    _stmt_stack[-1].append(value_209)
                                                                                    value_210 = _Cell("path")
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = _Cell(value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = _roots.keep(_Vector([value_212], 1))
                                                                                    local_t2p_l171_a234491217_213 = _roots.bind(_Cell(value_213))
                                                                                value_215 = _roots.keep(local_t2p_l171_a234491217_213)
                                                                                value_216 = value_215
                                                                            value_217 = _Cell(value_216)
                                                                            _stmt_stack[-1].append(value_217)
                                                                            value_218 = _Cell("toDotPath")
                                                                            _stmt_stack[-1].append(value_218)
                                                                            value_219 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_219)
                                                                            value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_205, value_207, value_217, value_218, value_219)
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = _Cell(value_220)
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = _Cell(value_222)
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = ""
                                                                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                                                                            _stmt_stack[-1].append(value_225)
                                                                            value_226 = _Cell(value_225)
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_223, value_226)
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = _Cell(value_227)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_194, value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            value_230 = _Cell(value_229)
                                                                            _stmt_stack[-1].append(value_230)
                                                                            value_231 = _roots.keep(_Vector([value_230], 1))
                                                                            local_t2p_l172_329f1406cf_231 = _roots.bind(_Cell(value_231))
                                                                        value_233 = _roots.keep(local_t2p_l172_329f1406cf_231)
                                                                        value_234 = value_233
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_187, value_189, value_191, value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = value_236
                                                        else:
                                                            pass
                                            value_94()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_238():
                                                nonlocal local_t2p_l161_56399994a4_87
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = local_t2p_l160_dba3228c45_82.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = local_t2p_l161_56399994a4_87
                                                    value_242 = value_241 + 1.0
                                                    value_243 = _Cell(value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_240, value_243)
                                                    local_t2p_l161_56399994a4_87 = value_244
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_238()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_90:
                                if value_90.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l173_06567c6827_244 = _roots.bind(_Cell(value_90.value))
                                        with _roots.heap.statement_context:
                                            value_246 = None
                                            try:
                                                try:
                                                    def value_248():
                                                        nonlocal local_t2p_l161_56399994a4_87
                                                        with _roots.heap.statement_context:
                                                            value_249 = local_t2p_l160_dba3228c45_82.get()
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_250)
                                                    value_248()
                                                except _Thrown as value_247:
                                                    if value_247.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l174_40543aba3e_251 = _roots.bind(_Cell(value_247.value))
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
                                        _stmt_stack.append([])
                                        try:
                                            value_253 = local_t2p_l173_06567c6827_244.get()
                                            _stmt_stack[-1].append(value_253)
                                            raise _Thrown("_exception_e18b50ad06c684", value_253, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_90:
                            value_89 = value_90
                        if not isinstance(value_89, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_89):
                                    _stmt_stack.append([])
                                    try:
                                        value_254 = local_t2p_l160_dba3228c45_82.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_255)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_90:
                                value_89 = value_90
                        if value_89 is not None:
                            raise value_89
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_257 = local_t2p_l152_3241db987f_7.get()
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_258)
                        _stmt_stack[-1].append(value_259)
                        local_t2p_l175_9a4619eb6b_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l175_9a4619eb6b_259
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = "join"
                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_262, value_265)
                        _stmt_stack[-1].append(value_266)
                        local_t2p_l176_e12fe5541c_266 = value_266
                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_266)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_268 = local_t2p_l175_9a4619eb6b_259
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = local_t2p_l176_e12fe5541c_266
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_269, value_271)
                        _stmt_stack[-1].append(value_272)
                        local_t2p_l177_6943ff4e80_272 = value_272
                        _roots.scopes[-1].append(local_t2p_l177_6943ff4e80_272)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_274 = local_t2p_l177_6943ff4e80_272
                    value_275 = _Cell(value_274)
                    _stmt_stack[-1].append(value_275)
                    value_276 = local_t2p_l175_9a4619eb6b_259
                    value_277 = _Cell(value_276)
                    _stmt_stack[-1].append(value_277)
                    value_278 = local_t2p_l176_e12fe5541c_266
                    value_279 = _Cell(value_278)
                    _stmt_stack[-1].append(value_279)
                    with _roots.heap.scope_context:
                        try:
                            value_280 = "\n"
                            value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                            value_282 = _Cell(value_281)
                            value_283 = _Vector([value_282], 1)
                            local_t2p_l178_3fae759af4_283 = _roots.bind(_Cell(value_283))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_285 = _roots.keep(local_t2p_l178_3fae759af4_283)
                        value_286 = value_285
                    value_287 = _Cell(value_286)
                    _stmt_stack[-1].append(value_287)
                    value_288 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_275, value_277, value_279, value_287)
                    _stmt_stack[-1].append(value_288)
                    value_289 = value_288
                raise _Return(value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_290)
                raise _Return(value_290)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d = False
def fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d, unit_05c5b9600a1d, unit_232313f05355, unit_3ba0cc875d5f, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_58e64ad79ed1, unit_5f1acd6a945c, unit_6748c8aed5c7, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_5 as unit_58e64ad79ed1
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_247c208d9d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dcae06f633.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l179_3f91bb9e57_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_3)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l179_3f91bb9e57_3
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("get")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:462")
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_getMessage")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(0.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("function _getMessage() {\n    const internals = this._zod;\n    internals.message ?? (internals.message = JSON.stringify(internals.def, util.jsonStringifyReplacer, 2));\n    return internals.message;\n}")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        def value_14():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_14()
                            return _Function(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772, invoke, clone, state._function_code(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_21e0ea8772), (state, ))
                        value_15 = _roots.keep(value_14())
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_6, value_7, value_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l179_3f91bb9e57_3
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("set")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_errors_js:661")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("_setMessage")
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(1.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("function _setMessage(value) {\n    this._zod.message = value;\n}")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        def value_29():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_29()
                            return _Function(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1, invoke, clone, state._function_code(unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_f33ba047d1), (state, ))
                        value_30 = _roots.keep(value_29())
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_23, value_24, value_25, value_26, value_27, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_21, value_22, value_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l179_3f91bb9e57_3
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_37)
                        value_38 = True
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_36, value_37, value_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l179_3f91bb9e57_3
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("configurable")
                        _stmt_stack[-1].append(value_44)
                        value_45 = True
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
                    value_49 = local_t2p_l179_3f91bb9e57_3
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_bc24dadaff.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l180_1b5db7117d_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l180_1b5db7117d_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("value")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("undefined")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(True)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_60, value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_58, value_59, value_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l180_1b5db7117d_55
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("enumerable")
                        _stmt_stack[-1].append(value_67)
                        value_68 = False
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_72 = local_t2p_l180_1b5db7117d_55
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = state.global____npm_cache_packages_e149b34141797f1bdf_689203b24d.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("WeakSet")
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(True)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_82 = _Cell("Object")
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(True)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell("prototype")
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("Error")
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(True)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_89, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("prototype")
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _roots.keep(_Vector([value_88, value_95], 2))
                                local_t2p_l181_d33c509333_96 = _roots.bind(_Cell(value_96))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = _roots.keep(local_t2p_l181_d33c509333_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _roots.keep(_Vector([value_102], 1))
                        local_t2p_l182_cadb927072_103 = _roots.bind(_Cell(value_103))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = _roots.keep(local_t2p_l182_cadb927072_103)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_81, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("initializer")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(2.0)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("(inst, def) => {\n    inst.name = \"$ZodError\";\n    // `_zod` is already non-enumerable: $constructor's init defined it with this same descriptor\n    _issuesDesc.value = def;\n    Object.defineProperty(inst, \"issues\", _issuesDesc);\n    // Clear the shared slot; a retained `value` pins the last error's issues.\n    _issuesDesc.value = undefined;\n    Object.defineProperty(inst, \"message\", _messageDesc);\n    /* `toString` lives as a non-enumerable lazy getter on the shared\n     * prototype; on first access it caches a per-instance closure so\n     * detached usage still works. */\n    const proto = Object.getPrototypeOf(inst);\n    if (!_installedToString.has(proto)) {\n        _installedToString.add(proto);\n        Object.defineProperty(proto, \"toString\", {\n            configurable: true,\n            enumerable: false,\n            get() {\n                const value = () => this.message;\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n                return value;\n            },\n            set(value) {\n                Object.defineProperty(this, \"toString\", { value, configurable: true, writable: true });\n            },\n        });\n    }\n}")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(False)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(True)
                _stmt_stack[-1].append(value_117)
                def value_118():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_118()
                    return _Function(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1, invoke, clone, state._function_code(unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_e4f6a4c0c1), (state, ))
                value_119 = _roots.keep(value_118())
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_112, value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_124 = state.global____npm_cache_packages_e149b34141797f1bdf_6d1b329ded.get()
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell("$constructor")
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("$constructor")
                _stmt_stack[-1].append(value_129)
                value_130 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_127, value_128, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_134 = "$ZodError"
                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("initializer")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _roots.keep(_Vector([value_136, value_141], 2))
                        local_t2p_l183_c8ce4b4dfb_142 = _roots.bind(_Cell(value_142))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = _roots.keep(local_t2p_l183_c8ce4b4dfb_142)
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell("$constructor")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(True)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_131, value_133, value_146, value_147, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_150)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_152 = state.global____npm_cache_packages_e149b34141797f1bdf_ba3dfad863.get()
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("$constructor")
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell("$constructor")
                _stmt_stack[-1].append(value_157)
                value_158 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_155, value_156, value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_162 = "$ZodError"
                        value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = state.global____npm_cache_packages_e149b34141797f1bdf_be857208c2.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("initializer")
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_166, value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell("undefined")
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(True)
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_170, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_174)
                                local_t2p_l184_b59a86a168_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l184_b59a86a168_174)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l184_b59a86a168_174
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell("Parent")
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell("Error")
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(True)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_179, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_182)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_184 = local_t2p_l184_b59a86a168_174
                            value_185 = value_184
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _roots.keep(_Vector([value_164, value_169, value_173, value_186], 4))
                        local_t2p_l185_cf50a3ed13_187 = _roots.bind(_Cell(value_187))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_189 = _roots.keep(local_t2p_l185_cf50a3ed13_187)
                    value_190 = value_189
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("$constructor")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_159, value_161, value_191, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_153, value_195)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b9766f671 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3, local_t2p_l408_0278637f05_4, local_t2p_l409_9f61996219_5, local_t2p_l410_988862de5b_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08 = True
    with state._heap.frame(state, (local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, local_t2p_l406_d8306e591d_2, local_t2p_l407_abe4c55afc_3, local_t2p_l408_0278637f05_4, local_t2p_l409_9f61996219_5, local_t2p_l410_988862de5b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l404_5f22ac6c13_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l411_d1da75cbbd_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l411_d1da75cbbd_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("issues")
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l410_988862de5b_6.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_17, value_18, value_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_22 = local_t2p_l411_d1da75cbbd_14
                            value_23 = value_22
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = _Vector([], 0)
                                local_t2p_l412_d6f2a82f83_25 = _roots.bind(_Cell(value_25))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = _roots.keep(local_t2p_l412_d6f2a82f83_25)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = local_t2p_l405_1e5446f27f_1.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_28, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = _roots.keep(local_t2p_l412_d6f2a82f83_25)
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l406_d8306e591d_2.get()
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("path")
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_33, value_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = _roots.keep(local_t2p_l412_d6f2a82f83_25)
                            value_41 = value_40
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _roots.keep(_Vector([value_24, value_44], 2))
                        local_t2p_l413_db0194291d_45 = _roots.bind(_Cell(value_45))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = _roots.keep(local_t2p_l413_db0194291d_45)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("processError")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_49, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9(state, local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9, unit_4bfbd134225b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_9 as unit_4bfbd134225b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36ee857dc9 = True
    with state._heap.frame(state, (local_t2p_l522_60f1e343f3_0, local_t2p_l523_dc52ff6926_1, local_t2p_l524_fe15ee999e_2, local_t2p_l525_a3d70e171d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l522_60f1e343f3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l523_dc52ff6926_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l525_a3d70e171d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4bfbd134225b.fn____npm_cache_packages_e149b34141797f1bdf_1c2decb952(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e55c0b538 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodRealError")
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
