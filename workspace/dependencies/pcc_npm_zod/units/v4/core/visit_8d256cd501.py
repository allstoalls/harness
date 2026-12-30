# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_b6a33e2be2(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f636f72655f76697369745f6a73_s7432705f7377697463685f627265616b5f31333234"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_b6a33e2be2._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_b6a33e2be2(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_29d37be136 = False
def fn____npm_cache_packages_e149b34141797f1bdf_29d37be136(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29d37be136"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_29d37be136, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_29d37be136:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_29d37be136 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("run")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l6_67104717c4_8 = value_8
                _roots.scopes[-1].append(local_t2p_l6_67104717c4_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l6_67104717c4_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("mapInner")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l7_cf2c831fd4_17 = value_17
                _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7_cf2c831fd4_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("fn")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l8_73d7c64049_26 = value_26
                _roots.scopes[-1].append(local_t2p_l8_73d7c64049_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("cache")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l9_48b1474cb7_30 = value_30
                _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l6_67104717c4_8
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("run")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(1.0)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("function run(s) {\n        const cached = cache.get(s);\n        if (cached === RESOLVING) {\n            // Non-lazy cycle. Defer to parse time, when the cache holds the finished node.\n            return new schemas.$ZodLazy({\n                type: \"lazy\",\n                getter: () => cache.get(s),\n            });\n        }\n        if (cached !== undefined)\n            return cached;\n        cache.set(s, RESOLVING);\n        const inner = mapInner(s);\n        const mapped = fn(inner, inner !== s);\n        cache.set(s, mapped);\n        return mapped;\n    }")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8_73d7c64049_26
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9_48b1474cb7_30
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7_cf2c831fd4_17
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        return value_45(value_47, value_49, value_51)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49), (state, capture0, capture1, capture2,))
                value_52 = _roots.keep(value_45(value_40, value_42, value_44))
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_34, value_35, value_36, value_37, value_38, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l7_cf2c831fd4_17
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("mapInner")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(1.0)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("function mapInner(s) {\n        const def = s._zod.def;\n        const kind = def.type;\n        switch (kind) {\n            case \"object\": {\n                const oldShape = def.shape;\n                const keys = Object.keys(oldShape);\n                let changed = false;\n                const newShape = {};\n                for (const k of keys) {\n                    const mapped = run(oldShape[k]);\n                    if (mapped !== oldShape[k])\n                        changed = true;\n                    newShape[k] = mapped;\n                }\n                let newCatchall = def.catchall;\n                if (def.catchall) {\n                    newCatchall = run(def.catchall);\n                    if (newCatchall !== def.catchall)\n                        changed = true;\n                }\n                return changed ? clone(s, { ...def, shape: newShape, catchall: newCatchall }) : s;\n            }\n            case \"array\": {\n                const mapped = run(def.element);\n                return mapped === def.element ? s : clone(s, { ...def, element: mapped });\n            }\n            case \"tuple\": {\n                const oldItems = def.items;\n                let changed = false;\n                const newItems = [];\n                for (const item of oldItems) {\n                    const mapped = run(item);\n                    if (mapped !== item)\n                        changed = true;\n                    newItems.push(mapped);\n                }\n                let newRest = def.rest;\n                if (def.rest) {\n                    newRest = run(def.rest);\n                    if (newRest !== def.rest)\n                        changed = true;\n                }\n                return changed ? clone(s, { ...def, items: newItems, rest: newRest }) : s;\n            }\n            case \"record\":\n            case \"map\": {\n                const newKey = run(def.keyType);\n                const newVal = run(def.valueType);\n                return newKey === def.keyType && newVal === def.valueType\n                    ? s\n                    : clone(s, { ...def, keyType: newKey, valueType: newVal });\n            }\n            case \"set\": {\n                const newVal = run(def.valueType);\n                return newVal === def.valueType ? s : clone(s, { ...def, valueType: newVal });\n            }\n            case \"union\": {\n                const oldOptions = def.options;\n                let changed = false;\n                const newOptions = [];\n                for (const opt of oldOptions) {\n                    const mapped = run(opt);\n                    if (mapped !== opt)\n                        changed = true;\n                    newOptions.push(mapped);\n                }\n                return changed ? clone(s, { ...def, options: newOptions }) : s;\n            }\n            case \"intersection\": {\n                const newLeft = run(def.left);\n                const newRight = run(def.right);\n                return newLeft === def.left && newRight === def.right\n                    ? s\n                    : clone(s, { ...def, left: newLeft, right: newRight });\n            }\n            case \"optional\":\n            case \"nullable\":\n            case \"default\":\n            case \"prefault\":\n            case \"catch\":\n            case \"readonly\":\n            case \"nonoptional\":\n            case \"promise\":\n            case \"success\": {\n                const newInner = run(def.innerType);\n                return newInner === def.innerType ? s : clone(s, { ...def, innerType: newInner });\n            }\n            case \"pipe\": {\n                const newIn = run(def.in);\n                const newOut = run(def.out);\n                return newIn === def.in && newOut === def.out ? s : clone(s, { ...def, in: newIn, out: newOut });\n            }\n            case \"function\": {\n                const newInput = run(def.input);\n                const newOutput = run(def.output);\n                return newInput === def.input && newOutput === def.output\n                    ? s\n                    : clone(s, { ...def, input: newInput, output: newOutput });\n            }\n            case \"lazy\": {\n                // Invoking the getter here would trip the cycle check, so lazy nodes always re-clone.\n                const original = def.getter;\n                // Drop the memo, or it shadows the new getter forever.\n                const { _cachedInner, ...rest } = def;\n                return clone(s, { ...rest, getter: () => run(original()) });\n            }\n            // A leaf by choice: `parts` are regex fragments, not data positions.\n            case \"template_literal\":\n            // Leaves.\n            case \"string\":\n            case \"number\":\n            case \"int\":\n            case \"boolean\":\n            case \"bigint\":\n            case \"symbol\":\n            case \"undefined\":\n            case \"null\":\n            case \"void\":\n            case \"never\":\n            case \"any\":\n            case \"unknown\":\n            case \"date\":\n            case \"nan\":\n            case \"enum\":\n            case \"literal\":\n            case \"file\":\n            case \"transform\":\n            case \"custom\":\n                return s;\n            default: {\n                // A new built-in kind becomes a compile error here; unknown user kinds fall through.\n                kind;\n                return s;\n            }\n        }\n    }")
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(True)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(True)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6_67104717c4_8
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        return value_66(value_68)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b), (state, capture0,))
                value_69 = _roots.keep(value_66(value_65))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_59, value_60, value_61, value_62, value_63, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_58, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l8_73d7c64049_26
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l5_b0cb50bf84_4.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = "function"
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_81, value_84)
                value_86 = value_85
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_88)
                if value_89:
                    value_91 = local_t2p_l5_b0cb50bf84_4.get()
                    _stmt_stack[-1].append(value_91)
                    value_90 = value_91
                else:
                    value_92 = _Cell("")
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(2.0)
                    _stmt_stack[-1].append(value_93)
                    value_94 = _Cell("(node, rewritten) => {\n            // A union of handlers isn't callable with one argument; handler `K` only ever sees kind `K`.\n            const h = fnOrHandlers[node._zod.def.type];\n            return h ? h(node, rewritten) : node;\n        }")
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(False)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell(True)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l5_b0cb50bf84_4.get()
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    def value_99(capture0):
                        def invoke(argument1, argument2, argument3, argument4):
                            return fn____npm_cache_packages_e149b34141797f1bdf_d02779f199(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                        def clone():
                            value_100 = capture0.get()
                            value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                            value_102 = _Cell(value_101)
                            return value_99(value_102)
                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d02779f199, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d02779f199), (state, capture0,))
                    value_103 = _roots.keep(value_99(value_98))
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_92, value_93, value_94, value_95, value_96, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_90 = value_105
                value_106 = _Cell(value_90)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_106)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_108 = local_t2p_l9_48b1474cb7_30
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("Map")
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                with _roots.heap.scope_context:
                    try:
                        value_114 = _Vector([], 0)
                        local_t2p_l10_bfb1783f2d_114 = _roots.bind(_Cell(value_114))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_116 = _roots.keep(local_t2p_l10_bfb1783f2d_114)
                    value_117 = value_116
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_113, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_120)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_122 = local_t2p_l6_67104717c4_8
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                with _roots.heap.scope_context:
                    try:
                        value_128 = local_t2p_l4_683efe3e44_3.get()
                        value_129 = _Cell(value_128)
                        value_130 = _Vector([value_129], 1)
                        local_t2p_l11_3de17e38ad_130 = _roots.bind(_Cell(value_130))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l11_3de17e38ad_130)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("run")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_125, value_127, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                _roots.operands[0].append(value_137)
                return value_137
            except (_Return, _Thrown) as _stmt_error:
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
                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_138)
                return value_138
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb, unit_232313f05355, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06cd51cf9e.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("Symbol")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(True)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_3, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = "z.visit/resolving"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        value_11 = _Cell(value_10)
                        value_12 = _Vector([value_11], 1)
                        local_t2p_l12_ce5cecb714_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l12_ce5cecb714_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("Symbol")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_6, value_8, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f = False
def fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f, unit_27fa1200fdb8, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l13_7c5e0b83ce_5 = _roots.bind(_Cell(value_5))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = local_t2p_l13_7c5e0b83ce_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b65a810ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("visit")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("visit_274")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l14_1e0578a88a_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l14_1e0578a88a_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("clone")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./util.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _roots.keep(_Vector([value_7], 1))
                local_t2p_l15_c11a0aeb31_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l15_c11a0aeb31_8
                _roots.operands[0].append(value_10)
                return value_10
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a690ba08a2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11156d9e25 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l16_0ee134e0ea_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l21_5df930dc86_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l21_5df930dc86_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l21_5df930dc86_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "get"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l22_ac72df1520_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l22_ac72df1520_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l21_5df930dc86_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l22_ac72df1520_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l23_70c7383ef8_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l23_70c7383ef8_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l21_5df930dc86_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l22_ac72df1520_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l17_abcbcd630c_1.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l24_80c640f929_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l24_80c640f929_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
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

def fn____npm_cache_packages_e149b34141797f1bdf_607ee715de(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_607ee715de"
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l25_e68f9c066f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l26_3953cfda15_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l30_f4b3324412_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l27_bbe1d21ecf_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l28_fa5f01525c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn____npm_cache_packages_e149b34141797f1bdf_77c619a7c2(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab(state, local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, local_t2p_l37_91a9f6584d_6, local_t2p_l38_1ba6fabe56_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab = True
    with state._heap.frame(state, (local_t2p_l31_c45a39a612_0, local_t2p_l32_adacdc6612_1, local_t2p_l33_2273933e52_2, local_t2p_l34_ff37ecc8ca_3, local_t2p_l35_b2aa569bbd_4, local_t2p_l36_817f2a98e4_5, local_t2p_l37_91a9f6584d_6, local_t2p_l38_1ba6fabe56_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("cached")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l39_f5e4bdac94_11 = value_11
                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("inner")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l40_8779ef86a9_15 = value_15
                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("mapped")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l41_2e65edf862_19 = value_19
                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l39_f5e4bdac94_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l32_adacdc6612_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l42_cf6373f4d7_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l42_cf6373f4d7_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "get"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l43_afdf41e8b9_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l42_cf6373f4d7_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l43_afdf41e8b9_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l44_98e87f3811_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l44_98e87f3811_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l42_cf6373f4d7_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l43_afdf41e8b9_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        try:
                            value_46 = local_t2p_l38_1ba6fabe56_7.get()
                            value_47 = _Cell(value_46)
                            value_48 = _Vector([value_47], 1)
                            local_t2p_l45_43479e4ff3_48 = _roots.bind(_Cell(value_48))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_50 = _roots.keep(local_t2p_l45_43479e4ff3_48)
                        value_51 = value_50
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = value_53
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l39_f5e4bdac94_11
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = state.global____npm_cache_packages_e149b34141797f1bdf_06cd51cf9e.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("RESOLVING")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_65)
                value_67 = value_66
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                if value_70:
                    _stmt_stack.append([])
                    try:
                        value_71 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("$ZodLazy")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_78)
                                        local_t2p_l46_1d7e83e9bb_78 = value_78
                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_78)
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l46_1d7e83e9bb_78
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = _Cell("type")
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = "lazy"
                                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_85)
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l46_1d7e83e9bb_78
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell("getter")
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell("getter")
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell("() => cache.get(s)")
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell(False)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(True)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = local_t2p_l32_adacdc6612_1.get()
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = local_t2p_l38_1ba6fabe56_7.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        def value_99(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return fn____npm_cache_packages_e149b34141797f1bdf_607ee715de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_100 = capture0.get()
                                                value_101 = _Cell(value_100)
                                                value_102 = capture1.get()
                                                value_103 = _storage._copy_e18b50ad06c684(value_102, True)
                                                value_104 = _Cell(value_103)
                                                return value_99(value_101, value_104)
                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_607ee715de, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_607ee715de), (state, capture0, capture1,))
                                        value_105 = _roots.keep(value_99(value_96, value_98))
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_90, value_91, value_92, value_93, value_94, value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_88, value_89, value_108)
                                    value_110 = local_t2p_l46_1d7e83e9bb_78
                                    value_111 = value_110
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _roots.keep(_Vector([value_112], 1))
                                local_t2p_l47_e24738c294_113 = _roots.bind(_Cell(value_113))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_115 = _roots.keep(local_t2p_l47_e24738c294_113)
                            value_116 = value_115
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_77, value_117)
                        _stmt_stack[-1].append(value_118)
                        _roots.operands[0].append(value_118)
                        return value_118
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l39_f5e4bdac94_11
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("undefined")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(True)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_123, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_122, value_126)
                value_128 = not (value_127)
                value_129 = value_128
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_129,))
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                if value_132:
                    _stmt_stack.append([])
                    try:
                        value_133 = local_t2p_l39_f5e4bdac94_11
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                        _stmt_stack[-1].append(value_135)
                        _roots.operands[0].append(value_135)
                        return value_135
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l32_adacdc6612_1.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                        _stmt_stack[-1].append(value_138)
                        local_t2p_l48_6e13c3f6c3_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_138)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_140 = local_t2p_l48_6e13c3f6c3_138
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = "set"
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_141, value_144)
                        _stmt_stack[-1].append(value_145)
                        local_t2p_l49_dfa465f779_145 = value_145
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_145)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l48_6e13c3f6c3_138
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l49_dfa465f779_145
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_148, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l50_a93244f920_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l50_a93244f920_151
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l48_6e13c3f6c3_138
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = local_t2p_l49_dfa465f779_145
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_159 = local_t2p_l38_1ba6fabe56_7.get()
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = state.global____npm_cache_packages_e149b34141797f1bdf_06cd51cf9e.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("RESOLVING")
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_162, value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _roots.keep(_Vector([value_160, value_165], 2))
                            local_t2p_l51_495981ac44_166 = _roots.bind(_Cell(value_166))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = _roots.keep(local_t2p_l51_495981ac44_166)
                        value_169 = value_168
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_154, value_156, value_158, value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = value_171
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_173 = local_t2p_l40_8779ef86a9_15
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = local_t2p_l33_2273933e52_2.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                with _roots.heap.scope_context:
                    try:
                        value_181 = local_t2p_l38_1ba6fabe56_7.get()
                        value_182 = _Cell(value_181)
                        value_183 = _Vector([value_182], 1)
                        local_t2p_l52_4223434bf1_183 = _roots.bind(_Cell(value_183))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_185 = _roots.keep(local_t2p_l52_4223434bf1_183)
                    value_186 = value_185
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell("mapInner")
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(True)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_178, value_180, value_187, value_188, value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_174, value_191)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_193 = local_t2p_l41_2e65edf862_19
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l31_c45a39a612_0.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l40_8779ef86a9_15
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = local_t2p_l40_8779ef86a9_15
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = local_t2p_l38_1ba6fabe56_7.get()
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_208, value_210)
                        value_212 = not (value_211)
                        value_213 = value_212
                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_213,))
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _roots.keep(_Vector([value_204, value_215], 2))
                        local_t2p_l53_5fc9cb59f5_216 = _roots.bind(_Cell(value_216))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_218 = _roots.keep(local_t2p_l53_5fc9cb59f5_216)
                    value_219 = value_218
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell("fn")
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(True)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_198, value_200, value_220, value_221, value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(value_223)
                _stmt_stack[-1].append(value_224)
                value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_194, value_224)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_226 = local_t2p_l32_adacdc6612_1.get()
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                        _stmt_stack[-1].append(value_228)
                        local_t2p_l54_0591951947_228 = value_228
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_228)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_230 = local_t2p_l54_0591951947_228
                        value_231 = _Cell(value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = "set"
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_231, value_234)
                        _stmt_stack[-1].append(value_235)
                        local_t2p_l55_88de113ff7_235 = value_235
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_237 = local_t2p_l54_0591951947_228
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = local_t2p_l55_88de113ff7_235
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_238, value_240)
                        _stmt_stack[-1].append(value_241)
                        local_t2p_l56_3eec12e389_241 = value_241
                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_241)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_243 = local_t2p_l56_3eec12e389_241
                    value_244 = _Cell(value_243)
                    _stmt_stack[-1].append(value_244)
                    value_245 = local_t2p_l54_0591951947_228
                    value_246 = _Cell(value_245)
                    _stmt_stack[-1].append(value_246)
                    value_247 = local_t2p_l55_88de113ff7_235
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_249 = local_t2p_l38_1ba6fabe56_7.get()
                            _stmt_stack[-1].append(value_249)
                            value_250 = _Cell(value_249)
                            _stmt_stack[-1].append(value_250)
                            value_251 = local_t2p_l41_2e65edf862_19
                            value_252 = _Cell(value_251)
                            _stmt_stack[-1].append(value_252)
                            value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = _roots.keep(_Vector([value_250, value_254], 2))
                            local_t2p_l57_b6d032597d_255 = _roots.bind(_Cell(value_255))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_257 = _roots.keep(local_t2p_l57_b6d032597d_255)
                        value_258 = value_257
                    value_259 = _Cell(value_258)
                    _stmt_stack[-1].append(value_259)
                    value_260 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_244, value_246, value_248, value_259)
                    _stmt_stack[-1].append(value_260)
                    value_261 = value_260
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_262 = local_t2p_l41_2e65edf862_19
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                _stmt_stack[-1].append(value_264)
                _roots.operands[0].append(value_264)
                return value_264
            except (_Return, _Thrown) as _stmt_error:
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
                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_265)
                return value_265
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49(state, local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, local_t2p_l63_db453540ac_5, local_t2p_l64_adcd6ff785_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d25849a49 = True
    with state._heap.frame(state, (local_t2p_l58_6c79e4146d_0, local_t2p_l59_1390630493_1, local_t2p_l60_9f8a8b22eb_2, local_t2p_l61_2f58a2b6a6_3, local_t2p_l62_b3013a9588_4, local_t2p_l63_db453540ac_5, local_t2p_l64_adcd6ff785_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l58_6c79e4146d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l59_1390630493_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l60_9f8a8b22eb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l64_adcd6ff785_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l61_2f58a2b6a6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l62_b3013a9588_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l63_db453540ac_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l64_adcd6ff785_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn____npm_cache_packages_e149b34141797f1bdf_1c1f8045ab(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f270b74532 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f270b74532(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f270b74532"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f270b74532, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f270b74532:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f270b74532 = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l65_f9c133897b_0.get()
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
                        value_12 = local_t2p_l66_5e235f308e_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        with _roots.heap.scope_context:
                            try:
                                value_18 = _Vector([], 0)
                                local_t2p_l70_df915044d4_18 = _roots.bind(_Cell(value_18))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = _roots.keep(local_t2p_l70_df915044d4_18)
                            value_21 = value_20
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("original")
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(True)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_22, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_26], 1))
                        local_t2p_l71_410ee583b3_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l71_410ee583b3_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("run")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_e149b34141797f1bdf_949687500f(state, local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, local_t2p_l76_7abea40ec6_4, local_t2p_l77_93acd82ba8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_949687500f"
    with state._heap.frame(state, (local_t2p_l72_8a8b358134_0, local_t2p_l73_0c46b7f83c_1, local_t2p_l74_dfd2936577_2, local_t2p_l75_8904cfc5f1_3, local_t2p_l76_7abea40ec6_4, local_t2p_l77_93acd82ba8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l72_8a8b358134_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l73_0c46b7f83c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l77_93acd82ba8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l74_dfd2936577_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l75_8904cfc5f1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = fn____npm_cache_packages_e149b34141797f1bdf_f270b74532(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62(state, local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, local_t2p_l82_620cd159b2_4, local_t2p_l83_8862fa430a_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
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
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62 = True
    with state._heap.frame(state, (local_t2p_l78_74f2c69a00_0, local_t2p_l79_e582939d8a_1, local_t2p_l80_57d75c6e32_2, local_t2p_l81_ac80d6242e_3, local_t2p_l82_620cd159b2_4, local_t2p_l83_8862fa430a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l84_b80febd6a6_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("kind")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l85_d19e62c43f_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l84_b80febd6a6_9.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l83_8862fa430a_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_zod")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("def")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l85_d19e62c43f_13.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l84_b80febd6a6_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("type")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l85_d19e62c43f_13.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l86_e42fdd540d_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_38)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l87_b8501ed3b0_39 = 41
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_41 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l87_b8501ed3b0_39
                                    value_44 = value_43 == 41
                                    value_45 = value_44
                                    if value_44:
                                        value_46 = local_t2p_l86_e42fdd540d_38
                                        value_47 = "object"
                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _storage._equal_e18b50ad06c684(value_46, value_48)
                                        value_45 = value_49
                                    if value_45:
                                        def value_50():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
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
                                    value_51 = local_t2p_l87_b8501ed3b0_39
                                    value_52 = value_51 == 41
                                    value_53 = value_52
                                    if value_52:
                                        value_54 = local_t2p_l86_e42fdd540d_38
                                        value_55 = "array"
                                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _storage._equal_e18b50ad06c684(value_54, value_56)
                                        value_53 = value_57
                                    if value_53:
                                        def value_58():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_58()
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
                                    value_59 = local_t2p_l87_b8501ed3b0_39
                                    value_60 = value_59 == 41
                                    value_61 = value_60
                                    if value_60:
                                        value_62 = local_t2p_l86_e42fdd540d_38
                                        value_63 = "tuple"
                                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _storage._equal_e18b50ad06c684(value_62, value_64)
                                        value_61 = value_65
                                    if value_61:
                                        def value_66():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_66()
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
                                    value_67 = local_t2p_l87_b8501ed3b0_39
                                    value_68 = value_67 == 41
                                    value_69 = value_68
                                    if value_68:
                                        value_70 = local_t2p_l86_e42fdd540d_38
                                        value_71 = "record"
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _storage._equal_e18b50ad06c684(value_70, value_72)
                                        value_69 = value_73
                                    if value_69:
                                        def value_74():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_74()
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
                                    value_75 = local_t2p_l87_b8501ed3b0_39
                                    value_76 = value_75 == 41
                                    value_77 = value_76
                                    if value_76:
                                        value_78 = local_t2p_l86_e42fdd540d_38
                                        value_79 = "map"
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _storage._equal_e18b50ad06c684(value_78, value_80)
                                        value_77 = value_81
                                    if value_77:
                                        def value_82():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_82()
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
                                    value_83 = local_t2p_l87_b8501ed3b0_39
                                    value_84 = value_83 == 41
                                    value_85 = value_84
                                    if value_84:
                                        value_86 = local_t2p_l86_e42fdd540d_38
                                        value_87 = "set"
                                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _storage._equal_e18b50ad06c684(value_86, value_88)
                                        value_85 = value_89
                                    if value_85:
                                        def value_90():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_90()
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
                                    value_91 = local_t2p_l87_b8501ed3b0_39
                                    value_92 = value_91 == 41
                                    value_93 = value_92
                                    if value_92:
                                        value_94 = local_t2p_l86_e42fdd540d_38
                                        value_95 = "union"
                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _storage._equal_e18b50ad06c684(value_94, value_96)
                                        value_93 = value_97
                                    if value_93:
                                        def value_98():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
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
                                    value_99 = local_t2p_l87_b8501ed3b0_39
                                    value_100 = value_99 == 41
                                    value_101 = value_100
                                    if value_100:
                                        value_102 = local_t2p_l86_e42fdd540d_38
                                        value_103 = "intersection"
                                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _storage._equal_e18b50ad06c684(value_102, value_104)
                                        value_101 = value_105
                                    if value_101:
                                        def value_106():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_106()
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
                                    value_107 = local_t2p_l87_b8501ed3b0_39
                                    value_108 = value_107 == 41
                                    value_109 = value_108
                                    if value_108:
                                        value_110 = local_t2p_l86_e42fdd540d_38
                                        value_111 = "optional"
                                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _storage._equal_e18b50ad06c684(value_110, value_112)
                                        value_109 = value_113
                                    if value_109:
                                        def value_114():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_114()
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
                                    value_115 = local_t2p_l87_b8501ed3b0_39
                                    value_116 = value_115 == 41
                                    value_117 = value_116
                                    if value_116:
                                        value_118 = local_t2p_l86_e42fdd540d_38
                                        value_119 = "nullable"
                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_119,))
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _storage._equal_e18b50ad06c684(value_118, value_120)
                                        value_117 = value_121
                                    if value_117:
                                        def value_122():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_122()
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
                                    value_123 = local_t2p_l87_b8501ed3b0_39
                                    value_124 = value_123 == 41
                                    value_125 = value_124
                                    if value_124:
                                        value_126 = local_t2p_l86_e42fdd540d_38
                                        value_127 = "default"
                                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _storage._equal_e18b50ad06c684(value_126, value_128)
                                        value_125 = value_129
                                    if value_125:
                                        def value_130():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_130()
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
                                    value_131 = local_t2p_l87_b8501ed3b0_39
                                    value_132 = value_131 == 41
                                    value_133 = value_132
                                    if value_132:
                                        value_134 = local_t2p_l86_e42fdd540d_38
                                        value_135 = "prefault"
                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_135,))
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _storage._equal_e18b50ad06c684(value_134, value_136)
                                        value_133 = value_137
                                    if value_133:
                                        def value_138():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 11
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_138()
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
                                    value_139 = local_t2p_l87_b8501ed3b0_39
                                    value_140 = value_139 == 41
                                    value_141 = value_140
                                    if value_140:
                                        value_142 = local_t2p_l86_e42fdd540d_38
                                        value_143 = "catch"
                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _storage._equal_e18b50ad06c684(value_142, value_144)
                                        value_141 = value_145
                                    if value_141:
                                        def value_146():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 12
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_146()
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
                                    value_147 = local_t2p_l87_b8501ed3b0_39
                                    value_148 = value_147 == 41
                                    value_149 = value_148
                                    if value_148:
                                        value_150 = local_t2p_l86_e42fdd540d_38
                                        value_151 = "readonly"
                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _storage._equal_e18b50ad06c684(value_150, value_152)
                                        value_149 = value_153
                                    if value_149:
                                        def value_154():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 13
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_154()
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
                                    value_155 = local_t2p_l87_b8501ed3b0_39
                                    value_156 = value_155 == 41
                                    value_157 = value_156
                                    if value_156:
                                        value_158 = local_t2p_l86_e42fdd540d_38
                                        value_159 = "nonoptional"
                                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _storage._equal_e18b50ad06c684(value_158, value_160)
                                        value_157 = value_161
                                    if value_157:
                                        def value_162():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 14
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_162()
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
                                    value_163 = local_t2p_l87_b8501ed3b0_39
                                    value_164 = value_163 == 41
                                    value_165 = value_164
                                    if value_164:
                                        value_166 = local_t2p_l86_e42fdd540d_38
                                        value_167 = "promise"
                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _storage._equal_e18b50ad06c684(value_166, value_168)
                                        value_165 = value_169
                                    if value_165:
                                        def value_170():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 15
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_170()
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
                                    value_171 = local_t2p_l87_b8501ed3b0_39
                                    value_172 = value_171 == 41
                                    value_173 = value_172
                                    if value_172:
                                        value_174 = local_t2p_l86_e42fdd540d_38
                                        value_175 = "success"
                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _storage._equal_e18b50ad06c684(value_174, value_176)
                                        value_173 = value_177
                                    if value_173:
                                        def value_178():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 16
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_178()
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
                                    value_179 = local_t2p_l87_b8501ed3b0_39
                                    value_180 = value_179 == 41
                                    value_181 = value_180
                                    if value_180:
                                        value_182 = local_t2p_l86_e42fdd540d_38
                                        value_183 = "pipe"
                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _storage._equal_e18b50ad06c684(value_182, value_184)
                                        value_181 = value_185
                                    if value_181:
                                        def value_186():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 17
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_186()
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
                                    value_187 = local_t2p_l87_b8501ed3b0_39
                                    value_188 = value_187 == 41
                                    value_189 = value_188
                                    if value_188:
                                        value_190 = local_t2p_l86_e42fdd540d_38
                                        value_191 = "function"
                                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _storage._equal_e18b50ad06c684(value_190, value_192)
                                        value_189 = value_193
                                    if value_189:
                                        def value_194():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_194()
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
                                    value_195 = local_t2p_l87_b8501ed3b0_39
                                    value_196 = value_195 == 41
                                    value_197 = value_196
                                    if value_196:
                                        value_198 = local_t2p_l86_e42fdd540d_38
                                        value_199 = "lazy"
                                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _storage._equal_e18b50ad06c684(value_198, value_200)
                                        value_197 = value_201
                                    if value_197:
                                        def value_202():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 19
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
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
                                    value_203 = local_t2p_l87_b8501ed3b0_39
                                    value_204 = value_203 == 41
                                    value_205 = value_204
                                    if value_204:
                                        value_206 = local_t2p_l86_e42fdd540d_38
                                        value_207 = "template_literal"
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _storage._equal_e18b50ad06c684(value_206, value_208)
                                        value_205 = value_209
                                    if value_205:
                                        def value_210():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 20
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_210()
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
                                    value_211 = local_t2p_l87_b8501ed3b0_39
                                    value_212 = value_211 == 41
                                    value_213 = value_212
                                    if value_212:
                                        value_214 = local_t2p_l86_e42fdd540d_38
                                        value_215 = "string"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _storage._equal_e18b50ad06c684(value_214, value_216)
                                        value_213 = value_217
                                    if value_213:
                                        def value_218():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 21
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_218()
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
                                    value_219 = local_t2p_l87_b8501ed3b0_39
                                    value_220 = value_219 == 41
                                    value_221 = value_220
                                    if value_220:
                                        value_222 = local_t2p_l86_e42fdd540d_38
                                        value_223 = "number"
                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _storage._equal_e18b50ad06c684(value_222, value_224)
                                        value_221 = value_225
                                    if value_221:
                                        def value_226():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 22
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_226()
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
                                    value_227 = local_t2p_l87_b8501ed3b0_39
                                    value_228 = value_227 == 41
                                    value_229 = value_228
                                    if value_228:
                                        value_230 = local_t2p_l86_e42fdd540d_38
                                        value_231 = "int"
                                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = _storage._equal_e18b50ad06c684(value_230, value_232)
                                        value_229 = value_233
                                    if value_229:
                                        def value_234():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 23
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_234()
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
                                    value_235 = local_t2p_l87_b8501ed3b0_39
                                    value_236 = value_235 == 41
                                    value_237 = value_236
                                    if value_236:
                                        value_238 = local_t2p_l86_e42fdd540d_38
                                        value_239 = "boolean"
                                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _storage._equal_e18b50ad06c684(value_238, value_240)
                                        value_237 = value_241
                                    if value_237:
                                        def value_242():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 24
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_242()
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
                                    value_243 = local_t2p_l87_b8501ed3b0_39
                                    value_244 = value_243 == 41
                                    value_245 = value_244
                                    if value_244:
                                        value_246 = local_t2p_l86_e42fdd540d_38
                                        value_247 = "bigint"
                                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _storage._equal_e18b50ad06c684(value_246, value_248)
                                        value_245 = value_249
                                    if value_245:
                                        def value_250():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_250()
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
                                    value_251 = local_t2p_l87_b8501ed3b0_39
                                    value_252 = value_251 == 41
                                    value_253 = value_252
                                    if value_252:
                                        value_254 = local_t2p_l86_e42fdd540d_38
                                        value_255 = "symbol"
                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _storage._equal_e18b50ad06c684(value_254, value_256)
                                        value_253 = value_257
                                    if value_253:
                                        def value_258():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 26
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_258()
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
                                    value_259 = local_t2p_l87_b8501ed3b0_39
                                    value_260 = value_259 == 41
                                    value_261 = value_260
                                    if value_260:
                                        value_262 = local_t2p_l86_e42fdd540d_38
                                        value_263 = "undefined"
                                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = _storage._equal_e18b50ad06c684(value_262, value_264)
                                        value_261 = value_265
                                    if value_261:
                                        def value_266():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_266()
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
                                    value_267 = local_t2p_l87_b8501ed3b0_39
                                    value_268 = value_267 == 41
                                    value_269 = value_268
                                    if value_268:
                                        value_270 = local_t2p_l86_e42fdd540d_38
                                        value_271 = "null"
                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _storage._equal_e18b50ad06c684(value_270, value_272)
                                        value_269 = value_273
                                    if value_269:
                                        def value_274():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 28
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_274()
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
                                    value_275 = local_t2p_l87_b8501ed3b0_39
                                    value_276 = value_275 == 41
                                    value_277 = value_276
                                    if value_276:
                                        value_278 = local_t2p_l86_e42fdd540d_38
                                        value_279 = "void"
                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _storage._equal_e18b50ad06c684(value_278, value_280)
                                        value_277 = value_281
                                    if value_277:
                                        def value_282():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 29
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_282()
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
                                    value_283 = local_t2p_l87_b8501ed3b0_39
                                    value_284 = value_283 == 41
                                    value_285 = value_284
                                    if value_284:
                                        value_286 = local_t2p_l86_e42fdd540d_38
                                        value_287 = "never"
                                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = _storage._equal_e18b50ad06c684(value_286, value_288)
                                        value_285 = value_289
                                    if value_285:
                                        def value_290():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 30
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_290()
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
                                    value_291 = local_t2p_l87_b8501ed3b0_39
                                    value_292 = value_291 == 41
                                    value_293 = value_292
                                    if value_292:
                                        value_294 = local_t2p_l86_e42fdd540d_38
                                        value_295 = "any"
                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _storage._equal_e18b50ad06c684(value_294, value_296)
                                        value_293 = value_297
                                    if value_293:
                                        def value_298():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 31
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_298()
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
                                    value_299 = local_t2p_l87_b8501ed3b0_39
                                    value_300 = value_299 == 41
                                    value_301 = value_300
                                    if value_300:
                                        value_302 = local_t2p_l86_e42fdd540d_38
                                        value_303 = "unknown"
                                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _storage._equal_e18b50ad06c684(value_302, value_304)
                                        value_301 = value_305
                                    if value_301:
                                        def value_306():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 32
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_306()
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
                                    value_307 = local_t2p_l87_b8501ed3b0_39
                                    value_308 = value_307 == 41
                                    value_309 = value_308
                                    if value_308:
                                        value_310 = local_t2p_l86_e42fdd540d_38
                                        value_311 = "date"
                                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _storage._equal_e18b50ad06c684(value_310, value_312)
                                        value_309 = value_313
                                    if value_309:
                                        def value_314():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_314()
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
                                    value_315 = local_t2p_l87_b8501ed3b0_39
                                    value_316 = value_315 == 41
                                    value_317 = value_316
                                    if value_316:
                                        value_318 = local_t2p_l86_e42fdd540d_38
                                        value_319 = "nan"
                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _storage._equal_e18b50ad06c684(value_318, value_320)
                                        value_317 = value_321
                                    if value_317:
                                        def value_322():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_322()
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
                                    value_323 = local_t2p_l87_b8501ed3b0_39
                                    value_324 = value_323 == 41
                                    value_325 = value_324
                                    if value_324:
                                        value_326 = local_t2p_l86_e42fdd540d_38
                                        value_327 = "enum"
                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _storage._equal_e18b50ad06c684(value_326, value_328)
                                        value_325 = value_329
                                    if value_325:
                                        def value_330():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_330()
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
                                    value_331 = local_t2p_l87_b8501ed3b0_39
                                    value_332 = value_331 == 41
                                    value_333 = value_332
                                    if value_332:
                                        value_334 = local_t2p_l86_e42fdd540d_38
                                        value_335 = "literal"
                                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = _storage._equal_e18b50ad06c684(value_334, value_336)
                                        value_333 = value_337
                                    if value_333:
                                        def value_338():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 36
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_338()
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
                                    value_339 = local_t2p_l87_b8501ed3b0_39
                                    value_340 = value_339 == 41
                                    value_341 = value_340
                                    if value_340:
                                        value_342 = local_t2p_l86_e42fdd540d_38
                                        value_343 = "file"
                                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _storage._equal_e18b50ad06c684(value_342, value_344)
                                        value_341 = value_345
                                    if value_341:
                                        def value_346():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 37
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_346()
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
                                    value_347 = local_t2p_l87_b8501ed3b0_39
                                    value_348 = value_347 == 41
                                    value_349 = value_348
                                    if value_348:
                                        value_350 = local_t2p_l86_e42fdd540d_38
                                        value_351 = "transform"
                                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _storage._equal_e18b50ad06c684(value_350, value_352)
                                        value_349 = value_353
                                    if value_349:
                                        def value_354():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 38
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_354()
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
                                    value_355 = local_t2p_l87_b8501ed3b0_39
                                    value_356 = value_355 == 41
                                    value_357 = value_356
                                    if value_356:
                                        value_358 = local_t2p_l86_e42fdd540d_38
                                        value_359 = "custom"
                                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _storage._equal_e18b50ad06c684(value_358, value_360)
                                        value_357 = value_361
                                    if value_357:
                                        def value_362():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 39
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_362()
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
                                    value_363 = local_t2p_l87_b8501ed3b0_39
                                    value_364 = value_363 == 41
                                    if value_364:
                                        def value_365():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            try:
                                                local_t2p_l87_b8501ed3b0_39 = 40
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_365()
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
                                    value_366 = local_t2p_l87_b8501ed3b0_39
                                    value_367 = value_366 <= 0
                                    if value_367:
                                        def value_368():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_369 = _Cell("oldShape")
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell(False)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_369, value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        local_t2p_l88_53a4f681e3_371 = _roots.bind(_Cell(value_371))
                                                    with _roots.heap.statement_context:
                                                        value_373 = _Cell("keys")
                                                        _stmt_stack[-1].append(value_373)
                                                        value_374 = _Cell(False)
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_373, value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        local_t2p_l89_8ab40717a2_375 = value_375
                                                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_375)
                                                    with _roots.heap.statement_context:
                                                        value_377 = _Cell("changed")
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = _Cell(True)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_377, value_378)
                                                        _stmt_stack[-1].append(value_379)
                                                        local_t2p_l90_7eadb0def4_379 = _roots.bind(_Cell(value_379))
                                                    with _roots.heap.statement_context:
                                                        value_381 = _Cell("newShape")
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(False)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_381, value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        local_t2p_l91_73f9084c56_383 = _roots.bind(_Cell(value_383))
                                                    with _roots.heap.statement_context:
                                                        value_385 = _Cell("newCatchall")
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(True)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_385, value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        local_t2p_l92_887e886a3b_387 = value_387
                                                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_387)
                                                    with _roots.heap.statement_context:
                                                        value_389 = local_t2p_l88_53a4f681e3_371.get()
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_391)
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = _Cell(value_393)
                                                        _stmt_stack[-1].append(value_394)
                                                        value_395 = _Cell("shape")
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_394, value_395)
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = _Cell(value_396)
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_390, value_397)
                                                    with _roots.heap.statement_context:
                                                        value_399 = local_t2p_l89_8ab40717a2_375
                                                        value_400 = _Cell(value_399)
                                                        _stmt_stack[-1].append(value_400)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_401 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = _Cell(True)
                                                                _stmt_stack[-1].append(value_402)
                                                                value_403 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_401, value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                local_t2p_l93_bae8f70828_403 = value_403
                                                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_403)
                                                            with _roots.heap.statement_context:
                                                                value_405 = local_t2p_l93_bae8f70828_403
                                                                value_406 = _Cell(value_405)
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = "keys"
                                                                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                                                                _stmt_stack[-1].append(value_408)
                                                                value_409 = _Cell(value_408)
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_406, value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                local_t2p_l94_457d2acd90_410 = value_410
                                                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_410)
                                                            with _roots.heap.statement_context:
                                                                value_412 = local_t2p_l93_bae8f70828_403
                                                                value_413 = _Cell(value_412)
                                                                _stmt_stack[-1].append(value_413)
                                                                value_414 = local_t2p_l94_457d2acd90_410
                                                                value_415 = _Cell(value_414)
                                                                _stmt_stack[-1].append(value_415)
                                                                value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_413, value_415)
                                                                _stmt_stack[-1].append(value_416)
                                                                local_t2p_l95_83189293b8_416 = value_416
                                                                _roots.scopes[-1].append(local_t2p_l95_83189293b8_416)
                                                            value_418 = local_t2p_l95_83189293b8_416
                                                            value_419 = _Cell(value_418)
                                                            _stmt_stack[-1].append(value_419)
                                                            value_420 = local_t2p_l93_bae8f70828_403
                                                            value_421 = _Cell(value_420)
                                                            _stmt_stack[-1].append(value_421)
                                                            value_422 = local_t2p_l94_457d2acd90_410
                                                            value_423 = _Cell(value_422)
                                                            _stmt_stack[-1].append(value_423)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_424 = local_t2p_l88_53a4f681e3_371.get()
                                                                    _stmt_stack[-1].append(value_424)
                                                                    value_425 = _Cell(value_424)
                                                                    _stmt_stack[-1].append(value_425)
                                                                    value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = _Cell(value_426)
                                                                    _stmt_stack[-1].append(value_427)
                                                                    value_428 = _roots.keep(_Vector([value_427], 1))
                                                                    local_t2p_l96_15cb31a92e_428 = _roots.bind(_Cell(value_428))
                                                                value_430 = _roots.keep(local_t2p_l96_15cb31a92e_428)
                                                                value_431 = value_430
                                                            value_432 = _Cell(value_431)
                                                            _stmt_stack[-1].append(value_432)
                                                            value_433 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_419, value_421, value_423, value_432)
                                                            _stmt_stack[-1].append(value_433)
                                                            value_434 = value_433
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_400, value_435)
                                                    with _roots.heap.statement_context:
                                                        value_437 = local_t2p_l90_7eadb0def4_379.get()
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell(value_437)
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = False
                                                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_439,))
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = _Cell(value_440)
                                                        _stmt_stack[-1].append(value_441)
                                                        value_442 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_438, value_441)
                                                    with _roots.heap.statement_context:
                                                        value_443 = local_t2p_l91_73f9084c56_383.get()
                                                        _stmt_stack[-1].append(value_443)
                                                        value_444 = _Cell(value_443)
                                                        _stmt_stack[-1].append(value_444)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_445 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_445)
                                                                local_t2p_l97_710aa6b62f_445 = value_445
                                                                _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_445)
                                                            value_447 = local_t2p_l97_710aa6b62f_445
                                                            value_448 = value_447
                                                        value_449 = _Cell(value_448)
                                                        _stmt_stack[-1].append(value_449)
                                                        value_450 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_444, value_449)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_451 = local_t2p_l89_8ab40717a2_375
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452)
                                                                _stmt_stack[-1].append(value_453)
                                                                value_454 = _Cell(value_453)
                                                                _stmt_stack[-1].append(value_454)
                                                                value_455 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_454)
                                                                _stmt_stack[-1].append(value_455)
                                                                local_t2p_l98_fb80d8a83a_455 = _roots.bind(_Cell(value_455))
                                                            with _roots.heap.statement_context:
                                                                value_457 = local_t2p_l98_fb80d8a83a_455.get()
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_458, value_459)
                                                                local_t2p_l99_92f082e013_460 = value_460
                                                            with _roots.heap.statement_context:
                                                                value_462 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_464 = local_t2p_l99_92f082e013_460
                                                                                    value_465 = value_464 >= 0.0
                                                                                    value_466 = value_465
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_466:
                                                                                    break
                                                                                try:
                                                                                    def value_467():
                                                                                        nonlocal local_t2p_l87_b8501ed3b0_39, local_t2p_l99_92f082e013_460
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_468 = local_t2p_l98_fb80d8a83a_455.get()
                                                                                                _stmt_stack[-1].append(value_468)
                                                                                                value_469 = _Cell(value_468)
                                                                                                _stmt_stack[-1].append(value_469)
                                                                                                value_470 = local_t2p_l99_92f082e013_460
                                                                                                value_471 = _Cell(value_470)
                                                                                                _stmt_stack[-1].append(value_471)
                                                                                                value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_469, value_471)
                                                                                                _stmt_stack[-1].append(value_472)
                                                                                                value_473 = _Cell(value_472)
                                                                                                _stmt_stack[-1].append(value_473)
                                                                                                value_474 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_473)
                                                                                                local_t2p_l100_b145b592de_474 = value_474
                                                                                            with _roots.heap.statement_context:
                                                                                                value_476 = _Cell("mapped")
                                                                                                _stmt_stack[-1].append(value_476)
                                                                                                value_477 = _Cell(False)
                                                                                                _stmt_stack[-1].append(value_477)
                                                                                                value_478 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_476, value_477)
                                                                                                _stmt_stack[-1].append(value_478)
                                                                                                local_t2p_l101_11840e347f_478 = value_478
                                                                                                _roots.scopes[-1].append(local_t2p_l101_11840e347f_478)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_480 = local_t2p_l101_11840e347f_478
                                                                                                value_481 = _Cell(value_480)
                                                                                                _stmt_stack[-1].append(value_481)
                                                                                                value_482 = local_t2p_l78_74f2c69a00_0.get()
                                                                                                _stmt_stack[-1].append(value_482)
                                                                                                value_483 = _Cell(value_482)
                                                                                                _stmt_stack[-1].append(value_483)
                                                                                                value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483)
                                                                                                _stmt_stack[-1].append(value_484)
                                                                                                value_485 = _Cell(value_484)
                                                                                                _stmt_stack[-1].append(value_485)
                                                                                                value_486 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_486)
                                                                                                value_487 = _Cell(value_486)
                                                                                                _stmt_stack[-1].append(value_487)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_488 = local_t2p_l88_53a4f681e3_371.get()
                                                                                                        _stmt_stack[-1].append(value_488)
                                                                                                        value_489 = _Cell(value_488)
                                                                                                        _stmt_stack[-1].append(value_489)
                                                                                                        value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                                                                                                        _stmt_stack[-1].append(value_490)
                                                                                                        value_491 = _Cell(value_490)
                                                                                                        _stmt_stack[-1].append(value_491)
                                                                                                        value_492 = local_t2p_l100_b145b592de_474
                                                                                                        value_493 = value_492
                                                                                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                                                                                        _stmt_stack[-1].append(value_494)
                                                                                                        value_495 = _Cell(value_494)
                                                                                                        _stmt_stack[-1].append(value_495)
                                                                                                        value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_491, value_495)
                                                                                                        _stmt_stack[-1].append(value_496)
                                                                                                        value_497 = _Cell(value_496)
                                                                                                        _stmt_stack[-1].append(value_497)
                                                                                                        value_498 = _roots.keep(_Vector([value_497], 1))
                                                                                                        local_t2p_l102_cfdbf1cea5_498 = _roots.bind(_Cell(value_498))
                                                                                                    value_500 = _roots.keep(local_t2p_l102_cfdbf1cea5_498)
                                                                                                    value_501 = value_500
                                                                                                value_502 = _Cell(value_501)
                                                                                                _stmt_stack[-1].append(value_502)
                                                                                                value_503 = _Cell("run")
                                                                                                _stmt_stack[-1].append(value_503)
                                                                                                value_504 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_504)
                                                                                                value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_485, value_487, value_502, value_503, value_504)
                                                                                                _stmt_stack[-1].append(value_505)
                                                                                                value_506 = _Cell(value_505)
                                                                                                _stmt_stack[-1].append(value_506)
                                                                                                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_481, value_506)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_508 = local_t2p_l101_11840e347f_478
                                                                                                value_509 = _Cell(value_508)
                                                                                                _stmt_stack[-1].append(value_509)
                                                                                                value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509)
                                                                                                _stmt_stack[-1].append(value_510)
                                                                                                value_511 = _Cell(value_510)
                                                                                                _stmt_stack[-1].append(value_511)
                                                                                                value_512 = local_t2p_l88_53a4f681e3_371.get()
                                                                                                _stmt_stack[-1].append(value_512)
                                                                                                value_513 = _Cell(value_512)
                                                                                                _stmt_stack[-1].append(value_513)
                                                                                                value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                                                                                _stmt_stack[-1].append(value_514)
                                                                                                value_515 = _Cell(value_514)
                                                                                                _stmt_stack[-1].append(value_515)
                                                                                                value_516 = local_t2p_l100_b145b592de_474
                                                                                                value_517 = value_516
                                                                                                value_518 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_517,))
                                                                                                _stmt_stack[-1].append(value_518)
                                                                                                value_519 = _Cell(value_518)
                                                                                                _stmt_stack[-1].append(value_519)
                                                                                                value_520 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_515, value_519)
                                                                                                _stmt_stack[-1].append(value_520)
                                                                                                value_521 = _Cell(value_520)
                                                                                                _stmt_stack[-1].append(value_521)
                                                                                                value_522 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_511, value_521)
                                                                                                value_523 = not (value_522)
                                                                                                value_524 = value_523
                                                                                                value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_524,))
                                                                                                _stmt_stack[-1].append(value_525)
                                                                                                value_526 = _Cell(value_525)
                                                                                                _stmt_stack[-1].append(value_526)
                                                                                                value_527 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_526)
                                                                                                if value_527:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_528 = True
                                                                                                                    value_529 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_528,))
                                                                                                                    local_t2p_l103_c6600a5705_529 = value_529
                                                                                                                    _roots.scopes[-1].append(local_t2p_l103_c6600a5705_529)
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_531 = local_t2p_l90_7eadb0def4_379.get()
                                                                                                                    _stmt_stack[-1].append(value_531)
                                                                                                                    value_532 = _Cell(value_531)
                                                                                                                    _stmt_stack[-1].append(value_532)
                                                                                                                    value_533 = local_t2p_l103_c6600a5705_529
                                                                                                                    value_534 = _Cell(value_533)
                                                                                                                    _stmt_stack[-1].append(value_534)
                                                                                                                    value_535 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_532, value_534)
                                                                                                                value_536 = local_t2p_l103_c6600a5705_529
                                                                                                                value_537 = value_536
                                                                                                            value_538 = _roots.keep(value_537)
                                                                                                else:
                                                                                                    pass
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_539 = local_t2p_l91_73f9084c56_383.get()
                                                                                                        _stmt_stack[-1].append(value_539)
                                                                                                        value_540 = _Cell(value_539)
                                                                                                        _stmt_stack[-1].append(value_540)
                                                                                                        value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_540)
                                                                                                        _stmt_stack[-1].append(value_541)
                                                                                                        local_t2p_l104_7e36effbcb_541 = value_541
                                                                                                        _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_541)
                                                                                                    try:
                                                                                                        value_543 = local_t2p_l100_b145b592de_474
                                                                                                        value_544 = value_543
                                                                                                        value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_544,))
                                                                                                        local_t2p_l105_94afa48e74_545 = value_545
                                                                                                        _roots.scopes[-1].append(local_t2p_l105_94afa48e74_545)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_547 = local_t2p_l101_11840e347f_478
                                                                                                            value_548 = _Cell(value_547)
                                                                                                            _stmt_stack[-1].append(value_548)
                                                                                                            value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548)
                                                                                                            _stmt_stack[-1].append(value_549)
                                                                                                            local_t2p_l106_ce297db04e_549 = value_549
                                                                                                            _roots.scopes[-1].append(local_t2p_l106_ce297db04e_549)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_551 = local_t2p_l104_7e36effbcb_541
                                                                                                            value_552 = _Cell(value_551)
                                                                                                            _stmt_stack[-1].append(value_552)
                                                                                                            value_553 = local_t2p_l105_94afa48e74_545
                                                                                                            value_554 = _Cell(value_553)
                                                                                                            _stmt_stack[-1].append(value_554)
                                                                                                            value_555 = local_t2p_l106_ce297db04e_549
                                                                                                            value_556 = _Cell(value_555)
                                                                                                            _stmt_stack[-1].append(value_556)
                                                                                                            value_557 = _Cell(True)
                                                                                                            _stmt_stack[-1].append(value_557)
                                                                                                            value_558 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_552, value_554, value_556, value_557)
                                                                                                        value_559 = local_t2p_l106_ce297db04e_549
                                                                                                        value_560 = value_559
                                                                                                    value_561 = _roots.keep(value_560)
                                                                                    value_467()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    def value_562():
                                                                                        nonlocal local_t2p_l87_b8501ed3b0_39, local_t2p_l99_92f082e013_460
                                                                                        with _roots.heap.statement_context:
                                                                                            value_563 = local_t2p_l98_fb80d8a83a_455.get()
                                                                                            _stmt_stack[-1].append(value_563)
                                                                                            value_564 = _Cell(value_563)
                                                                                            _stmt_stack[-1].append(value_564)
                                                                                            value_565 = local_t2p_l99_92f082e013_460
                                                                                            value_566 = value_565 + 1.0
                                                                                            value_567 = _Cell(value_566)
                                                                                            _stmt_stack[-1].append(value_567)
                                                                                            value_568 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_564, value_567)
                                                                                            local_t2p_l99_92f082e013_460 = value_568
                                                                                    value_562()
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_463:
                                                                        if value_463.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l107_4e12ac27c8_568 = _roots.bind(_Cell(value_463.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_570 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_572():
                                                                                                nonlocal local_t2p_l87_b8501ed3b0_39, local_t2p_l99_92f082e013_460
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_573 = local_t2p_l98_fb80d8a83a_455.get()
                                                                                                    _stmt_stack[-1].append(value_573)
                                                                                                    value_574 = _Cell(value_573)
                                                                                                    _stmt_stack[-1].append(value_574)
                                                                                                    value_575 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_574)
                                                                                            value_572()
                                                                                        except _Thrown as value_571:
                                                                                            if value_571.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l108_d9cd7b3475_575 = _roots.bind(_Cell(value_571.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_571:
                                                                                        value_570 = value_571
                                                                                    if not isinstance(value_570, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_570):
                                                                                                pass
                                                                                        except BaseException as value_571:
                                                                                            value_570 = value_571
                                                                                    if value_570 is not None:
                                                                                        raise value_570
                                                                                with _roots.heap.statement_context:
                                                                                    value_577 = local_t2p_l107_4e12ac27c8_568.get()
                                                                                    _stmt_stack[-1].append(value_577)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_577, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_463:
                                                                    value_462 = value_463
                                                                if not isinstance(value_462, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_462):
                                                                            with _roots.heap.statement_context:
                                                                                value_578 = local_t2p_l98_fb80d8a83a_455.get()
                                                                                _stmt_stack[-1].append(value_578)
                                                                                value_579 = _Cell(value_578)
                                                                                _stmt_stack[-1].append(value_579)
                                                                                value_580 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_579)
                                                                    except BaseException as value_463:
                                                                        value_462 = value_463
                                                                if value_462 is not None:
                                                                    raise value_462
                                                    with _roots.heap.statement_context:
                                                        value_581 = local_t2p_l92_887e886a3b_387
                                                        value_582 = _Cell(value_581)
                                                        _stmt_stack[-1].append(value_582)
                                                        value_583 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_583)
                                                        value_584 = _Cell(value_583)
                                                        _stmt_stack[-1].append(value_584)
                                                        value_585 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_584)
                                                        _stmt_stack[-1].append(value_585)
                                                        value_586 = _Cell(value_585)
                                                        _stmt_stack[-1].append(value_586)
                                                        value_587 = _Cell("catchall")
                                                        _stmt_stack[-1].append(value_587)
                                                        value_588 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_586, value_587)
                                                        _stmt_stack[-1].append(value_588)
                                                        value_589 = _Cell(value_588)
                                                        _stmt_stack[-1].append(value_589)
                                                        value_590 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_582, value_589)
                                                    with _roots.heap.statement_context:
                                                        value_591 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = _Cell(value_591)
                                                        _stmt_stack[-1].append(value_592)
                                                        value_593 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_592)
                                                        _stmt_stack[-1].append(value_593)
                                                        value_594 = _Cell(value_593)
                                                        _stmt_stack[-1].append(value_594)
                                                        value_595 = _Cell("catchall")
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_594, value_595)
                                                        _stmt_stack[-1].append(value_596)
                                                        value_597 = _Cell(value_596)
                                                        _stmt_stack[-1].append(value_597)
                                                        value_598 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_597)
                                                        if value_598:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_599 = local_t2p_l78_74f2c69a00_0.get()
                                                                            _stmt_stack[-1].append(value_599)
                                                                            value_600 = _Cell(value_599)
                                                                            _stmt_stack[-1].append(value_600)
                                                                            value_601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_600)
                                                                            _stmt_stack[-1].append(value_601)
                                                                            value_602 = _Cell(value_601)
                                                                            _stmt_stack[-1].append(value_602)
                                                                            value_603 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_603)
                                                                            value_604 = _Cell(value_603)
                                                                            _stmt_stack[-1].append(value_604)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_605 = local_t2p_l84_b80febd6a6_9.get()
                                                                                    _stmt_stack[-1].append(value_605)
                                                                                    value_606 = _Cell(value_605)
                                                                                    _stmt_stack[-1].append(value_606)
                                                                                    value_607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_606)
                                                                                    _stmt_stack[-1].append(value_607)
                                                                                    value_608 = _Cell(value_607)
                                                                                    _stmt_stack[-1].append(value_608)
                                                                                    value_609 = _Cell("catchall")
                                                                                    _stmt_stack[-1].append(value_609)
                                                                                    value_610 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_608, value_609)
                                                                                    _stmt_stack[-1].append(value_610)
                                                                                    value_611 = _Cell(value_610)
                                                                                    _stmt_stack[-1].append(value_611)
                                                                                    value_612 = _roots.keep(_Vector([value_611], 1))
                                                                                    local_t2p_l109_9cb708f1bd_612 = _roots.bind(_Cell(value_612))
                                                                                value_614 = _roots.keep(local_t2p_l109_9cb708f1bd_612)
                                                                                value_615 = value_614
                                                                            value_616 = _Cell(value_615)
                                                                            _stmt_stack[-1].append(value_616)
                                                                            value_617 = _Cell("run")
                                                                            _stmt_stack[-1].append(value_617)
                                                                            value_618 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_618)
                                                                            value_619 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_602, value_604, value_616, value_617, value_618)
                                                                            _stmt_stack[-1].append(value_619)
                                                                            local_t2p_l110_ea352cdc7a_619 = value_619
                                                                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_619)
                                                                        with _roots.heap.statement_context:
                                                                            value_621 = local_t2p_l92_887e886a3b_387
                                                                            value_622 = _Cell(value_621)
                                                                            _stmt_stack[-1].append(value_622)
                                                                            value_623 = local_t2p_l110_ea352cdc7a_619
                                                                            value_624 = _Cell(value_623)
                                                                            _stmt_stack[-1].append(value_624)
                                                                            value_625 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_622, value_624)
                                                                        value_626 = local_t2p_l110_ea352cdc7a_619
                                                                        value_627 = value_626
                                                                    value_628 = _roots.keep(value_627)
                                                            with _roots.heap.statement_context:
                                                                value_629 = local_t2p_l92_887e886a3b_387
                                                                value_630 = _Cell(value_629)
                                                                _stmt_stack[-1].append(value_630)
                                                                value_631 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_630)
                                                                _stmt_stack[-1].append(value_631)
                                                                value_632 = _Cell(value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = _Cell(value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = _Cell(value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                value_637 = _Cell("catchall")
                                                                _stmt_stack[-1].append(value_637)
                                                                value_638 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_636, value_637)
                                                                _stmt_stack[-1].append(value_638)
                                                                value_639 = _Cell(value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_632, value_639)
                                                                value_641 = not (value_640)
                                                                value_642 = value_641
                                                                value_643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_642,))
                                                                _stmt_stack[-1].append(value_643)
                                                                value_644 = _Cell(value_643)
                                                                _stmt_stack[-1].append(value_644)
                                                                value_645 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_644)
                                                                if value_645:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_646 = True
                                                                                    value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_646,))
                                                                                    local_t2p_l111_90fcc95819_647 = value_647
                                                                                    _roots.scopes[-1].append(local_t2p_l111_90fcc95819_647)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_649 = local_t2p_l90_7eadb0def4_379.get()
                                                                                    _stmt_stack[-1].append(value_649)
                                                                                    value_650 = _Cell(value_649)
                                                                                    _stmt_stack[-1].append(value_650)
                                                                                    value_651 = local_t2p_l111_90fcc95819_647
                                                                                    value_652 = _Cell(value_651)
                                                                                    _stmt_stack[-1].append(value_652)
                                                                                    value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_650, value_652)
                                                                                value_654 = local_t2p_l111_90fcc95819_647
                                                                                value_655 = value_654
                                                                            value_656 = _roots.keep(value_655)
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_657 = local_t2p_l90_7eadb0def4_379.get()
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = _Cell(value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = _Cell(value_659)
                                                        _stmt_stack[-1].append(value_660)
                                                        value_661 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_660)
                                                        if value_661:
                                                            value_663 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_663)
                                                            value_664 = _Cell(value_663)
                                                            _stmt_stack[-1].append(value_664)
                                                            value_665 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_665)
                                                            value_666 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_666)
                                                            value_667 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_664, value_665, value_666)
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = _Cell(value_667)
                                                            _stmt_stack[-1].append(value_668)
                                                            value_669 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_669)
                                                            value_670 = _Cell(value_669)
                                                            _stmt_stack[-1].append(value_670)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_671 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = _Cell(value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_673 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_673)
                                                                            local_t2p_l112_d2555c70f0_673 = value_673
                                                                            _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_673)
                                                                        with _roots.heap.statement_context:
                                                                            value_675 = local_t2p_l112_d2555c70f0_673
                                                                            value_676 = _Cell(value_675)
                                                                            _stmt_stack[-1].append(value_676)
                                                                            value_677 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_677)
                                                                            value_678 = _Cell(value_677)
                                                                            _stmt_stack[-1].append(value_678)
                                                                            value_679 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_678)
                                                                            _stmt_stack[-1].append(value_679)
                                                                            value_680 = _Cell(value_679)
                                                                            _stmt_stack[-1].append(value_680)
                                                                            value_681 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_676, value_680)
                                                                        with _roots.heap.statement_context:
                                                                            value_682 = local_t2p_l112_d2555c70f0_673
                                                                            value_683 = _Cell(value_682)
                                                                            _stmt_stack[-1].append(value_683)
                                                                            value_684 = _Cell("shape")
                                                                            _stmt_stack[-1].append(value_684)
                                                                            value_685 = local_t2p_l91_73f9084c56_383.get()
                                                                            _stmt_stack[-1].append(value_685)
                                                                            value_686 = _Cell(value_685)
                                                                            _stmt_stack[-1].append(value_686)
                                                                            value_687 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_686)
                                                                            _stmt_stack[-1].append(value_687)
                                                                            value_688 = _Cell(value_687)
                                                                            _stmt_stack[-1].append(value_688)
                                                                            value_689 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_683, value_684, value_688)
                                                                        with _roots.heap.statement_context:
                                                                            value_690 = local_t2p_l112_d2555c70f0_673
                                                                            value_691 = _Cell(value_690)
                                                                            _stmt_stack[-1].append(value_691)
                                                                            value_692 = _Cell("catchall")
                                                                            _stmt_stack[-1].append(value_692)
                                                                            value_693 = local_t2p_l92_887e886a3b_387
                                                                            value_694 = _Cell(value_693)
                                                                            _stmt_stack[-1].append(value_694)
                                                                            value_695 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_694)
                                                                            _stmt_stack[-1].append(value_695)
                                                                            value_696 = _Cell(value_695)
                                                                            _stmt_stack[-1].append(value_696)
                                                                            value_697 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_691, value_692, value_696)
                                                                        value_698 = local_t2p_l112_d2555c70f0_673
                                                                        value_699 = value_698
                                                                    value_700 = _Cell(value_699)
                                                                    _stmt_stack[-1].append(value_700)
                                                                    value_701 = _roots.keep(_Vector([value_672, value_700], 2))
                                                                    local_t2p_l113_2af19f2002_701 = _roots.bind(_Cell(value_701))
                                                                value_703 = _roots.keep(local_t2p_l113_2af19f2002_701)
                                                                value_704 = value_703
                                                            value_705 = _Cell(value_704)
                                                            _stmt_stack[-1].append(value_705)
                                                            value_706 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_706)
                                                            value_707 = _Cell(True)
                                                            _stmt_stack[-1].append(value_707)
                                                            value_708 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_668, value_670, value_705, value_706, value_707)
                                                            _stmt_stack[-1].append(value_708)
                                                            value_662 = value_708
                                                        else:
                                                            value_709 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_709)
                                                            value_662 = value_709
                                                        raise _Return(value_662)
                                        value_368()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_710 = local_t2p_l87_b8501ed3b0_39
                                    value_711 = value_710 <= 1
                                    if value_711:
                                        def value_712():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_713 = _Cell("mapped")
                                                        _stmt_stack[-1].append(value_713)
                                                        value_714 = _Cell(False)
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_713, value_714)
                                                        _stmt_stack[-1].append(value_715)
                                                        local_t2p_l114_c1b047f1d0_715 = value_715
                                                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_715)
                                                    with _roots.heap.statement_context:
                                                        value_717 = local_t2p_l114_c1b047f1d0_715
                                                        value_718 = _Cell(value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell(value_721)
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_725 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_725)
                                                                value_726 = _Cell(value_725)
                                                                _stmt_stack[-1].append(value_726)
                                                                value_727 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_726)
                                                                _stmt_stack[-1].append(value_727)
                                                                value_728 = _Cell(value_727)
                                                                _stmt_stack[-1].append(value_728)
                                                                value_729 = _Cell("element")
                                                                _stmt_stack[-1].append(value_729)
                                                                value_730 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_728, value_729)
                                                                _stmt_stack[-1].append(value_730)
                                                                value_731 = _Cell(value_730)
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = _roots.keep(_Vector([value_731], 1))
                                                                local_t2p_l115_7d3eede67d_732 = _roots.bind(_Cell(value_732))
                                                            value_734 = _roots.keep(local_t2p_l115_7d3eede67d_732)
                                                            value_735 = value_734
                                                        value_736 = _Cell(value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = _Cell("run")
                                                        _stmt_stack[-1].append(value_737)
                                                        value_738 = _Cell(True)
                                                        _stmt_stack[-1].append(value_738)
                                                        value_739 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_722, value_724, value_736, value_737, value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = _Cell(value_739)
                                                        _stmt_stack[-1].append(value_740)
                                                        value_741 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_718, value_740)
                                                    with _roots.heap.statement_context:
                                                        value_742 = local_t2p_l114_c1b047f1d0_715
                                                        value_743 = _Cell(value_742)
                                                        _stmt_stack[-1].append(value_743)
                                                        value_744 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_743)
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = _Cell(value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = _Cell(value_746)
                                                        _stmt_stack[-1].append(value_747)
                                                        value_748 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_747)
                                                        _stmt_stack[-1].append(value_748)
                                                        value_749 = _Cell(value_748)
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = _Cell("element")
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_749, value_750)
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_745, value_752)
                                                        value_754 = value_753
                                                        value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_754,))
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        value_757 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_756)
                                                        if value_757:
                                                            value_759 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_759)
                                                            value_758 = value_759
                                                        else:
                                                            value_760 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_760)
                                                            value_761 = _Cell(value_760)
                                                            _stmt_stack[-1].append(value_761)
                                                            value_762 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_762)
                                                            value_763 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_763)
                                                            value_764 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_761, value_762, value_763)
                                                            _stmt_stack[-1].append(value_764)
                                                            value_765 = _Cell(value_764)
                                                            _stmt_stack[-1].append(value_765)
                                                            value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_766)
                                                            value_767 = _Cell(value_766)
                                                            _stmt_stack[-1].append(value_767)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_768 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_768)
                                                                    value_769 = _Cell(value_768)
                                                                    _stmt_stack[-1].append(value_769)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_770 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_770)
                                                                            local_t2p_l116_1b5eaeac14_770 = value_770
                                                                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_770)
                                                                        with _roots.heap.statement_context:
                                                                            value_772 = local_t2p_l116_1b5eaeac14_770
                                                                            value_773 = _Cell(value_772)
                                                                            _stmt_stack[-1].append(value_773)
                                                                            value_774 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_774)
                                                                            value_775 = _Cell(value_774)
                                                                            _stmt_stack[-1].append(value_775)
                                                                            value_776 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_775)
                                                                            _stmt_stack[-1].append(value_776)
                                                                            value_777 = _Cell(value_776)
                                                                            _stmt_stack[-1].append(value_777)
                                                                            value_778 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_773, value_777)
                                                                        with _roots.heap.statement_context:
                                                                            value_779 = local_t2p_l116_1b5eaeac14_770
                                                                            value_780 = _Cell(value_779)
                                                                            _stmt_stack[-1].append(value_780)
                                                                            value_781 = _Cell("element")
                                                                            _stmt_stack[-1].append(value_781)
                                                                            value_782 = local_t2p_l114_c1b047f1d0_715
                                                                            value_783 = _Cell(value_782)
                                                                            _stmt_stack[-1].append(value_783)
                                                                            value_784 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_783)
                                                                            _stmt_stack[-1].append(value_784)
                                                                            value_785 = _Cell(value_784)
                                                                            _stmt_stack[-1].append(value_785)
                                                                            value_786 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_780, value_781, value_785)
                                                                        value_787 = local_t2p_l116_1b5eaeac14_770
                                                                        value_788 = value_787
                                                                    value_789 = _Cell(value_788)
                                                                    _stmt_stack[-1].append(value_789)
                                                                    value_790 = _roots.keep(_Vector([value_769, value_789], 2))
                                                                    local_t2p_l117_eddef7ff3e_790 = _roots.bind(_Cell(value_790))
                                                                value_792 = _roots.keep(local_t2p_l117_eddef7ff3e_790)
                                                                value_793 = value_792
                                                            value_794 = _Cell(value_793)
                                                            _stmt_stack[-1].append(value_794)
                                                            value_795 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_795)
                                                            value_796 = _Cell(True)
                                                            _stmt_stack[-1].append(value_796)
                                                            value_797 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_765, value_767, value_794, value_795, value_796)
                                                            _stmt_stack[-1].append(value_797)
                                                            value_758 = value_797
                                                        raise _Return(value_758)
                                        value_712()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_798 = local_t2p_l87_b8501ed3b0_39
                                    value_799 = value_798 <= 2
                                    if value_799:
                                        def value_800():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_801 = _Cell("oldItems")
                                                        _stmt_stack[-1].append(value_801)
                                                        value_802 = _Cell(False)
                                                        _stmt_stack[-1].append(value_802)
                                                        value_803 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_801, value_802)
                                                        _stmt_stack[-1].append(value_803)
                                                        local_t2p_l118_0f6ac37989_803 = value_803
                                                        _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_803)
                                                    with _roots.heap.statement_context:
                                                        value_805 = _Cell("changed")
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = _Cell(True)
                                                        _stmt_stack[-1].append(value_806)
                                                        value_807 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_805, value_806)
                                                        _stmt_stack[-1].append(value_807)
                                                        local_t2p_l119_ee62bc8e3f_807 = _roots.bind(_Cell(value_807))
                                                    with _roots.heap.statement_context:
                                                        value_809 = _Cell("newItems")
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = _Cell(False)
                                                        _stmt_stack[-1].append(value_810)
                                                        value_811 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_809, value_810)
                                                        _stmt_stack[-1].append(value_811)
                                                        local_t2p_l120_83e9545801_811 = _roots.bind(_Cell(value_811))
                                                    with _roots.heap.statement_context:
                                                        value_813 = _Cell("newRest")
                                                        _stmt_stack[-1].append(value_813)
                                                        value_814 = _Cell(True)
                                                        _stmt_stack[-1].append(value_814)
                                                        value_815 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_813, value_814)
                                                        _stmt_stack[-1].append(value_815)
                                                        local_t2p_l121_e79894b9e9_815 = value_815
                                                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_815)
                                                    with _roots.heap.statement_context:
                                                        value_817 = local_t2p_l118_0f6ac37989_803
                                                        value_818 = _Cell(value_817)
                                                        _stmt_stack[-1].append(value_818)
                                                        value_819 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_819)
                                                        value_820 = _Cell(value_819)
                                                        _stmt_stack[-1].append(value_820)
                                                        value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                                                        _stmt_stack[-1].append(value_821)
                                                        value_822 = _Cell(value_821)
                                                        _stmt_stack[-1].append(value_822)
                                                        value_823 = _Cell("items")
                                                        _stmt_stack[-1].append(value_823)
                                                        value_824 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_822, value_823)
                                                        _stmt_stack[-1].append(value_824)
                                                        value_825 = _Cell(value_824)
                                                        _stmt_stack[-1].append(value_825)
                                                        value_826 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_818, value_825)
                                                    with _roots.heap.statement_context:
                                                        value_827 = local_t2p_l119_ee62bc8e3f_807.get()
                                                        _stmt_stack[-1].append(value_827)
                                                        value_828 = _Cell(value_827)
                                                        _stmt_stack[-1].append(value_828)
                                                        value_829 = False
                                                        value_830 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_829,))
                                                        _stmt_stack[-1].append(value_830)
                                                        value_831 = _Cell(value_830)
                                                        _stmt_stack[-1].append(value_831)
                                                        value_832 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_828, value_831)
                                                    with _roots.heap.statement_context:
                                                        value_833 = local_t2p_l120_83e9545801_811.get()
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = _Cell(value_833)
                                                        _stmt_stack[-1].append(value_834)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_835 = _Vector([], 0)
                                                                local_t2p_l122_6062ad4e09_835 = _roots.bind(_Cell(value_835))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_837 = _roots.keep(local_t2p_l122_6062ad4e09_835)
                                                            value_838 = value_837
                                                        value_839 = _Cell(value_838)
                                                        _stmt_stack[-1].append(value_839)
                                                        value_840 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_839)
                                                        _stmt_stack[-1].append(value_840)
                                                        value_841 = _Cell(value_840)
                                                        _stmt_stack[-1].append(value_841)
                                                        value_842 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_834, value_841)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_843 = local_t2p_l118_0f6ac37989_803
                                                                value_844 = _Cell(value_843)
                                                                _stmt_stack[-1].append(value_844)
                                                                value_845 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_844)
                                                                _stmt_stack[-1].append(value_845)
                                                                value_846 = _Cell(value_845)
                                                                _stmt_stack[-1].append(value_846)
                                                                value_847 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_846)
                                                                _stmt_stack[-1].append(value_847)
                                                                local_t2p_l123_b768544202_847 = _roots.bind(_Cell(value_847))
                                                            with _roots.heap.statement_context:
                                                                value_849 = local_t2p_l123_b768544202_847.get()
                                                                _stmt_stack[-1].append(value_849)
                                                                value_850 = _Cell(value_849)
                                                                _stmt_stack[-1].append(value_850)
                                                                value_851 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_851)
                                                                value_852 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_850, value_851)
                                                                local_t2p_l124_90f030d837_852 = value_852
                                                            with _roots.heap.statement_context:
                                                                value_854 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_856 = local_t2p_l124_90f030d837_852
                                                                                    value_857 = value_856 >= 0.0
                                                                                    value_858 = value_857
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_858:
                                                                                    break
                                                                                try:
                                                                                    def value_859():
                                                                                        nonlocal local_t2p_l124_90f030d837_852, local_t2p_l87_b8501ed3b0_39
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_860 = local_t2p_l123_b768544202_847.get()
                                                                                                _stmt_stack[-1].append(value_860)
                                                                                                value_861 = _Cell(value_860)
                                                                                                _stmt_stack[-1].append(value_861)
                                                                                                value_862 = local_t2p_l124_90f030d837_852
                                                                                                value_863 = _Cell(value_862)
                                                                                                _stmt_stack[-1].append(value_863)
                                                                                                value_864 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_861, value_863)
                                                                                                _stmt_stack[-1].append(value_864)
                                                                                                local_t2p_l125_dfc203f750_864 = value_864
                                                                                                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_864)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_866 = _Cell("mapped")
                                                                                                _stmt_stack[-1].append(value_866)
                                                                                                value_867 = _Cell(False)
                                                                                                _stmt_stack[-1].append(value_867)
                                                                                                value_868 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_866, value_867)
                                                                                                _stmt_stack[-1].append(value_868)
                                                                                                local_t2p_l126_a538c967b7_868 = value_868
                                                                                                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_868)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_870 = local_t2p_l126_a538c967b7_868
                                                                                                value_871 = _Cell(value_870)
                                                                                                _stmt_stack[-1].append(value_871)
                                                                                                value_872 = local_t2p_l78_74f2c69a00_0.get()
                                                                                                _stmt_stack[-1].append(value_872)
                                                                                                value_873 = _Cell(value_872)
                                                                                                _stmt_stack[-1].append(value_873)
                                                                                                value_874 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_873)
                                                                                                _stmt_stack[-1].append(value_874)
                                                                                                value_875 = _Cell(value_874)
                                                                                                _stmt_stack[-1].append(value_875)
                                                                                                value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_876)
                                                                                                value_877 = _Cell(value_876)
                                                                                                _stmt_stack[-1].append(value_877)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_878 = local_t2p_l125_dfc203f750_864
                                                                                                        value_879 = _Cell(value_878)
                                                                                                        value_880 = _Vector([value_879], 1)
                                                                                                        local_t2p_l127_ca7e0756c7_880 = _roots.bind(_Cell(value_880))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_882 = _roots.keep(local_t2p_l127_ca7e0756c7_880)
                                                                                                    value_883 = value_882
                                                                                                value_884 = _Cell(value_883)
                                                                                                _stmt_stack[-1].append(value_884)
                                                                                                value_885 = _Cell("run")
                                                                                                _stmt_stack[-1].append(value_885)
                                                                                                value_886 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_886)
                                                                                                value_887 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_875, value_877, value_884, value_885, value_886)
                                                                                                _stmt_stack[-1].append(value_887)
                                                                                                value_888 = _Cell(value_887)
                                                                                                _stmt_stack[-1].append(value_888)
                                                                                                value_889 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_871, value_888)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_890 = local_t2p_l126_a538c967b7_868
                                                                                                value_891 = _Cell(value_890)
                                                                                                _stmt_stack[-1].append(value_891)
                                                                                                value_892 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_891)
                                                                                                _stmt_stack[-1].append(value_892)
                                                                                                value_893 = _Cell(value_892)
                                                                                                _stmt_stack[-1].append(value_893)
                                                                                                value_894 = local_t2p_l125_dfc203f750_864
                                                                                                value_895 = _Cell(value_894)
                                                                                                _stmt_stack[-1].append(value_895)
                                                                                                value_896 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_893, value_895)
                                                                                                value_897 = not (value_896)
                                                                                                value_898 = value_897
                                                                                                value_899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_898,))
                                                                                                _stmt_stack[-1].append(value_899)
                                                                                                value_900 = _Cell(value_899)
                                                                                                _stmt_stack[-1].append(value_900)
                                                                                                value_901 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_900)
                                                                                                if value_901:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_902 = True
                                                                                                                    value_903 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_902,))
                                                                                                                    local_t2p_l128_3a025aedb1_903 = value_903
                                                                                                                    _roots.scopes[-1].append(local_t2p_l128_3a025aedb1_903)
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_905 = local_t2p_l119_ee62bc8e3f_807.get()
                                                                                                                    _stmt_stack[-1].append(value_905)
                                                                                                                    value_906 = _Cell(value_905)
                                                                                                                    _stmt_stack[-1].append(value_906)
                                                                                                                    value_907 = local_t2p_l128_3a025aedb1_903
                                                                                                                    value_908 = _Cell(value_907)
                                                                                                                    _stmt_stack[-1].append(value_908)
                                                                                                                    value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_906, value_908)
                                                                                                                value_910 = local_t2p_l128_3a025aedb1_903
                                                                                                                value_911 = value_910
                                                                                                            value_912 = _roots.keep(value_911)
                                                                                                else:
                                                                                                    pass
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_913 = local_t2p_l120_83e9545801_811.get()
                                                                                                        _stmt_stack[-1].append(value_913)
                                                                                                        value_914 = _Cell(value_913)
                                                                                                        _stmt_stack[-1].append(value_914)
                                                                                                        value_915 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_914)
                                                                                                        _stmt_stack[-1].append(value_915)
                                                                                                        local_t2p_l129_56603719a4_915 = value_915
                                                                                                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_915)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_917 = local_t2p_l129_56603719a4_915
                                                                                                        value_918 = _Cell(value_917)
                                                                                                        _stmt_stack[-1].append(value_918)
                                                                                                        value_919 = "push"
                                                                                                        value_920 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_919,))
                                                                                                        _stmt_stack[-1].append(value_920)
                                                                                                        value_921 = _Cell(value_920)
                                                                                                        _stmt_stack[-1].append(value_921)
                                                                                                        value_922 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_918, value_921)
                                                                                                        _stmt_stack[-1].append(value_922)
                                                                                                        local_t2p_l130_57da4bd172_922 = value_922
                                                                                                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_922)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_924 = local_t2p_l129_56603719a4_915
                                                                                                        value_925 = _Cell(value_924)
                                                                                                        _stmt_stack[-1].append(value_925)
                                                                                                        value_926 = local_t2p_l130_57da4bd172_922
                                                                                                        value_927 = _Cell(value_926)
                                                                                                        _stmt_stack[-1].append(value_927)
                                                                                                        value_928 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_925, value_927)
                                                                                                        _stmt_stack[-1].append(value_928)
                                                                                                        local_t2p_l131_8161343142_928 = value_928
                                                                                                        _roots.scopes[-1].append(local_t2p_l131_8161343142_928)
                                                                                                    value_930 = local_t2p_l131_8161343142_928
                                                                                                    value_931 = _Cell(value_930)
                                                                                                    _stmt_stack[-1].append(value_931)
                                                                                                    value_932 = local_t2p_l129_56603719a4_915
                                                                                                    value_933 = _Cell(value_932)
                                                                                                    _stmt_stack[-1].append(value_933)
                                                                                                    value_934 = local_t2p_l130_57da4bd172_922
                                                                                                    value_935 = _Cell(value_934)
                                                                                                    _stmt_stack[-1].append(value_935)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_936 = local_t2p_l126_a538c967b7_868
                                                                                                            value_937 = _Cell(value_936)
                                                                                                            _stmt_stack[-1].append(value_937)
                                                                                                            value_938 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_937)
                                                                                                            _stmt_stack[-1].append(value_938)
                                                                                                            value_939 = _Cell(value_938)
                                                                                                            _stmt_stack[-1].append(value_939)
                                                                                                            value_940 = _roots.keep(_Vector([value_939], 1))
                                                                                                            local_t2p_l132_5f21fb8a24_940 = _roots.bind(_Cell(value_940))
                                                                                                        value_942 = _roots.keep(local_t2p_l132_5f21fb8a24_940)
                                                                                                        value_943 = value_942
                                                                                                    value_944 = _Cell(value_943)
                                                                                                    _stmt_stack[-1].append(value_944)
                                                                                                    value_945 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_931, value_933, value_935, value_944)
                                                                                                    _stmt_stack[-1].append(value_945)
                                                                                                    value_946 = value_945
                                                                                    value_859()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    def value_947():
                                                                                        nonlocal local_t2p_l124_90f030d837_852, local_t2p_l87_b8501ed3b0_39
                                                                                        with _roots.heap.statement_context:
                                                                                            value_948 = local_t2p_l123_b768544202_847.get()
                                                                                            _stmt_stack[-1].append(value_948)
                                                                                            value_949 = _Cell(value_948)
                                                                                            _stmt_stack[-1].append(value_949)
                                                                                            value_950 = local_t2p_l124_90f030d837_852
                                                                                            value_951 = value_950 + 1.0
                                                                                            value_952 = _Cell(value_951)
                                                                                            _stmt_stack[-1].append(value_952)
                                                                                            value_953 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_949, value_952)
                                                                                            local_t2p_l124_90f030d837_852 = value_953
                                                                                    value_947()
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_855:
                                                                        if value_855.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l133_93c8fd8dd5_953 = _roots.bind(_Cell(value_855.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_955 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_957():
                                                                                                nonlocal local_t2p_l124_90f030d837_852, local_t2p_l87_b8501ed3b0_39
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_958 = local_t2p_l123_b768544202_847.get()
                                                                                                    _stmt_stack[-1].append(value_958)
                                                                                                    value_959 = _Cell(value_958)
                                                                                                    _stmt_stack[-1].append(value_959)
                                                                                                    value_960 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_959)
                                                                                            value_957()
                                                                                        except _Thrown as value_956:
                                                                                            if value_956.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l134_a802cd0be7_960 = _roots.bind(_Cell(value_956.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_956:
                                                                                        value_955 = value_956
                                                                                    if not isinstance(value_955, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_955):
                                                                                                pass
                                                                                        except BaseException as value_956:
                                                                                            value_955 = value_956
                                                                                    if value_955 is not None:
                                                                                        raise value_955
                                                                                with _roots.heap.statement_context:
                                                                                    value_962 = local_t2p_l133_93c8fd8dd5_953.get()
                                                                                    _stmt_stack[-1].append(value_962)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_962, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_855:
                                                                    value_854 = value_855
                                                                if not isinstance(value_854, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_854):
                                                                            with _roots.heap.statement_context:
                                                                                value_963 = local_t2p_l123_b768544202_847.get()
                                                                                _stmt_stack[-1].append(value_963)
                                                                                value_964 = _Cell(value_963)
                                                                                _stmt_stack[-1].append(value_964)
                                                                                value_965 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_964)
                                                                    except BaseException as value_855:
                                                                        value_854 = value_855
                                                                if value_854 is not None:
                                                                    raise value_854
                                                    with _roots.heap.statement_context:
                                                        value_966 = local_t2p_l121_e79894b9e9_815
                                                        value_967 = _Cell(value_966)
                                                        _stmt_stack[-1].append(value_967)
                                                        value_968 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_968)
                                                        value_969 = _Cell(value_968)
                                                        _stmt_stack[-1].append(value_969)
                                                        value_970 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_969)
                                                        _stmt_stack[-1].append(value_970)
                                                        value_971 = _Cell(value_970)
                                                        _stmt_stack[-1].append(value_971)
                                                        value_972 = _Cell("rest")
                                                        _stmt_stack[-1].append(value_972)
                                                        value_973 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_971, value_972)
                                                        _stmt_stack[-1].append(value_973)
                                                        value_974 = _Cell(value_973)
                                                        _stmt_stack[-1].append(value_974)
                                                        value_975 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_967, value_974)
                                                    with _roots.heap.statement_context:
                                                        value_976 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_976)
                                                        value_977 = _Cell(value_976)
                                                        _stmt_stack[-1].append(value_977)
                                                        value_978 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_977)
                                                        _stmt_stack[-1].append(value_978)
                                                        value_979 = _Cell(value_978)
                                                        _stmt_stack[-1].append(value_979)
                                                        value_980 = _Cell("rest")
                                                        _stmt_stack[-1].append(value_980)
                                                        value_981 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_979, value_980)
                                                        _stmt_stack[-1].append(value_981)
                                                        value_982 = _Cell(value_981)
                                                        _stmt_stack[-1].append(value_982)
                                                        value_983 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_982)
                                                        if value_983:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_984 = local_t2p_l78_74f2c69a00_0.get()
                                                                            _stmt_stack[-1].append(value_984)
                                                                            value_985 = _Cell(value_984)
                                                                            _stmt_stack[-1].append(value_985)
                                                                            value_986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_985)
                                                                            _stmt_stack[-1].append(value_986)
                                                                            value_987 = _Cell(value_986)
                                                                            _stmt_stack[-1].append(value_987)
                                                                            value_988 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_988)
                                                                            value_989 = _Cell(value_988)
                                                                            _stmt_stack[-1].append(value_989)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_990 = local_t2p_l84_b80febd6a6_9.get()
                                                                                    _stmt_stack[-1].append(value_990)
                                                                                    value_991 = _Cell(value_990)
                                                                                    _stmt_stack[-1].append(value_991)
                                                                                    value_992 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_991)
                                                                                    _stmt_stack[-1].append(value_992)
                                                                                    value_993 = _Cell(value_992)
                                                                                    _stmt_stack[-1].append(value_993)
                                                                                    value_994 = _Cell("rest")
                                                                                    _stmt_stack[-1].append(value_994)
                                                                                    value_995 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_993, value_994)
                                                                                    _stmt_stack[-1].append(value_995)
                                                                                    value_996 = _Cell(value_995)
                                                                                    _stmt_stack[-1].append(value_996)
                                                                                    value_997 = _roots.keep(_Vector([value_996], 1))
                                                                                    local_t2p_l135_096085a258_997 = _roots.bind(_Cell(value_997))
                                                                                value_999 = _roots.keep(local_t2p_l135_096085a258_997)
                                                                                value_1000 = value_999
                                                                            value_1001 = _Cell(value_1000)
                                                                            _stmt_stack[-1].append(value_1001)
                                                                            value_1002 = _Cell("run")
                                                                            _stmt_stack[-1].append(value_1002)
                                                                            value_1003 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1003)
                                                                            value_1004 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_987, value_989, value_1001, value_1002, value_1003)
                                                                            _stmt_stack[-1].append(value_1004)
                                                                            local_t2p_l136_ae846fa7aa_1004 = value_1004
                                                                            _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_1004)
                                                                        with _roots.heap.statement_context:
                                                                            value_1006 = local_t2p_l121_e79894b9e9_815
                                                                            value_1007 = _Cell(value_1006)
                                                                            _stmt_stack[-1].append(value_1007)
                                                                            value_1008 = local_t2p_l136_ae846fa7aa_1004
                                                                            value_1009 = _Cell(value_1008)
                                                                            _stmt_stack[-1].append(value_1009)
                                                                            value_1010 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1007, value_1009)
                                                                        value_1011 = local_t2p_l136_ae846fa7aa_1004
                                                                        value_1012 = value_1011
                                                                    value_1013 = _roots.keep(value_1012)
                                                            with _roots.heap.statement_context:
                                                                value_1014 = local_t2p_l121_e79894b9e9_815
                                                                value_1015 = _Cell(value_1014)
                                                                _stmt_stack[-1].append(value_1015)
                                                                value_1016 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1015)
                                                                _stmt_stack[-1].append(value_1016)
                                                                value_1017 = _Cell(value_1016)
                                                                _stmt_stack[-1].append(value_1017)
                                                                value_1018 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1018)
                                                                value_1019 = _Cell(value_1018)
                                                                _stmt_stack[-1].append(value_1019)
                                                                value_1020 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1019)
                                                                _stmt_stack[-1].append(value_1020)
                                                                value_1021 = _Cell(value_1020)
                                                                _stmt_stack[-1].append(value_1021)
                                                                value_1022 = _Cell("rest")
                                                                _stmt_stack[-1].append(value_1022)
                                                                value_1023 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1021, value_1022)
                                                                _stmt_stack[-1].append(value_1023)
                                                                value_1024 = _Cell(value_1023)
                                                                _stmt_stack[-1].append(value_1024)
                                                                value_1025 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1017, value_1024)
                                                                value_1026 = not (value_1025)
                                                                value_1027 = value_1026
                                                                value_1028 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1027,))
                                                                _stmt_stack[-1].append(value_1028)
                                                                value_1029 = _Cell(value_1028)
                                                                _stmt_stack[-1].append(value_1029)
                                                                value_1030 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1029)
                                                                if value_1030:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_1031 = True
                                                                                    value_1032 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1031,))
                                                                                    local_t2p_l137_81d478ef98_1032 = value_1032
                                                                                    _roots.scopes[-1].append(local_t2p_l137_81d478ef98_1032)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_1034 = local_t2p_l119_ee62bc8e3f_807.get()
                                                                                    _stmt_stack[-1].append(value_1034)
                                                                                    value_1035 = _Cell(value_1034)
                                                                                    _stmt_stack[-1].append(value_1035)
                                                                                    value_1036 = local_t2p_l137_81d478ef98_1032
                                                                                    value_1037 = _Cell(value_1036)
                                                                                    _stmt_stack[-1].append(value_1037)
                                                                                    value_1038 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1035, value_1037)
                                                                                value_1039 = local_t2p_l137_81d478ef98_1032
                                                                                value_1040 = value_1039
                                                                            value_1041 = _roots.keep(value_1040)
                                                                else:
                                                                    pass
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1042 = local_t2p_l119_ee62bc8e3f_807.get()
                                                        _stmt_stack[-1].append(value_1042)
                                                        value_1043 = _Cell(value_1042)
                                                        _stmt_stack[-1].append(value_1043)
                                                        value_1044 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1043)
                                                        _stmt_stack[-1].append(value_1044)
                                                        value_1045 = _Cell(value_1044)
                                                        _stmt_stack[-1].append(value_1045)
                                                        value_1046 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1045)
                                                        if value_1046:
                                                            value_1048 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1048)
                                                            value_1049 = _Cell(value_1048)
                                                            _stmt_stack[-1].append(value_1049)
                                                            value_1050 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1050)
                                                            value_1051 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1051)
                                                            value_1052 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1049, value_1050, value_1051)
                                                            _stmt_stack[-1].append(value_1052)
                                                            value_1053 = _Cell(value_1052)
                                                            _stmt_stack[-1].append(value_1053)
                                                            value_1054 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1054)
                                                            value_1055 = _Cell(value_1054)
                                                            _stmt_stack[-1].append(value_1055)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1056 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1056)
                                                                    value_1057 = _Cell(value_1056)
                                                                    _stmt_stack[-1].append(value_1057)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1058 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1058)
                                                                            local_t2p_l138_ca7e7b6362_1058 = value_1058
                                                                            _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_1058)
                                                                        with _roots.heap.statement_context:
                                                                            value_1060 = local_t2p_l138_ca7e7b6362_1058
                                                                            value_1061 = _Cell(value_1060)
                                                                            _stmt_stack[-1].append(value_1061)
                                                                            value_1062 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1062)
                                                                            value_1063 = _Cell(value_1062)
                                                                            _stmt_stack[-1].append(value_1063)
                                                                            value_1064 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1063)
                                                                            _stmt_stack[-1].append(value_1064)
                                                                            value_1065 = _Cell(value_1064)
                                                                            _stmt_stack[-1].append(value_1065)
                                                                            value_1066 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1061, value_1065)
                                                                        with _roots.heap.statement_context:
                                                                            value_1067 = local_t2p_l138_ca7e7b6362_1058
                                                                            value_1068 = _Cell(value_1067)
                                                                            _stmt_stack[-1].append(value_1068)
                                                                            value_1069 = _Cell("items")
                                                                            _stmt_stack[-1].append(value_1069)
                                                                            value_1070 = local_t2p_l120_83e9545801_811.get()
                                                                            _stmt_stack[-1].append(value_1070)
                                                                            value_1071 = _Cell(value_1070)
                                                                            _stmt_stack[-1].append(value_1071)
                                                                            value_1072 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1071)
                                                                            _stmt_stack[-1].append(value_1072)
                                                                            value_1073 = _Cell(value_1072)
                                                                            _stmt_stack[-1].append(value_1073)
                                                                            value_1074 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1068, value_1069, value_1073)
                                                                        with _roots.heap.statement_context:
                                                                            value_1075 = local_t2p_l138_ca7e7b6362_1058
                                                                            value_1076 = _Cell(value_1075)
                                                                            _stmt_stack[-1].append(value_1076)
                                                                            value_1077 = _Cell("rest")
                                                                            _stmt_stack[-1].append(value_1077)
                                                                            value_1078 = local_t2p_l121_e79894b9e9_815
                                                                            value_1079 = _Cell(value_1078)
                                                                            _stmt_stack[-1].append(value_1079)
                                                                            value_1080 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1079)
                                                                            _stmt_stack[-1].append(value_1080)
                                                                            value_1081 = _Cell(value_1080)
                                                                            _stmt_stack[-1].append(value_1081)
                                                                            value_1082 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1076, value_1077, value_1081)
                                                                        value_1083 = local_t2p_l138_ca7e7b6362_1058
                                                                        value_1084 = value_1083
                                                                    value_1085 = _Cell(value_1084)
                                                                    _stmt_stack[-1].append(value_1085)
                                                                    value_1086 = _roots.keep(_Vector([value_1057, value_1085], 2))
                                                                    local_t2p_l139_5521bc3a57_1086 = _roots.bind(_Cell(value_1086))
                                                                value_1088 = _roots.keep(local_t2p_l139_5521bc3a57_1086)
                                                                value_1089 = value_1088
                                                            value_1090 = _Cell(value_1089)
                                                            _stmt_stack[-1].append(value_1090)
                                                            value_1091 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1091)
                                                            value_1092 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1092)
                                                            value_1093 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1053, value_1055, value_1090, value_1091, value_1092)
                                                            _stmt_stack[-1].append(value_1093)
                                                            value_1047 = value_1093
                                                        else:
                                                            value_1094 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1094)
                                                            value_1047 = value_1094
                                                        raise _Return(value_1047)
                                        value_800()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1095 = local_t2p_l87_b8501ed3b0_39
                                    value_1096 = value_1095 <= 3
                                    if value_1096:
                                        pass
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
                                    value_1097 = local_t2p_l87_b8501ed3b0_39
                                    value_1098 = value_1097 <= 4
                                    if value_1098:
                                        def value_1099():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1100 = _Cell("newKey")
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1101)
                                                        value_1102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1100, value_1101)
                                                        _stmt_stack[-1].append(value_1102)
                                                        local_t2p_l140_e536a2cffc_1102 = value_1102
                                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_1102)
                                                    with _roots.heap.statement_context:
                                                        value_1104 = _Cell("newVal")
                                                        _stmt_stack[-1].append(value_1104)
                                                        value_1105 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1105)
                                                        value_1106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1104, value_1105)
                                                        _stmt_stack[-1].append(value_1106)
                                                        local_t2p_l141_870182163f_1106 = value_1106
                                                        _roots.scopes[-1].append(local_t2p_l141_870182163f_1106)
                                                    with _roots.heap.statement_context:
                                                        value_1108 = local_t2p_l140_e536a2cffc_1102
                                                        value_1109 = _Cell(value_1108)
                                                        _stmt_stack[-1].append(value_1109)
                                                        value_1110 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1110)
                                                        value_1111 = _Cell(value_1110)
                                                        _stmt_stack[-1].append(value_1111)
                                                        value_1112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1111)
                                                        _stmt_stack[-1].append(value_1112)
                                                        value_1113 = _Cell(value_1112)
                                                        _stmt_stack[-1].append(value_1113)
                                                        value_1114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1114)
                                                        value_1115 = _Cell(value_1114)
                                                        _stmt_stack[-1].append(value_1115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1116 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1116)
                                                                value_1117 = _Cell(value_1116)
                                                                _stmt_stack[-1].append(value_1117)
                                                                value_1118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1117)
                                                                _stmt_stack[-1].append(value_1118)
                                                                value_1119 = _Cell(value_1118)
                                                                _stmt_stack[-1].append(value_1119)
                                                                value_1120 = _Cell("keyType")
                                                                _stmt_stack[-1].append(value_1120)
                                                                value_1121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1119, value_1120)
                                                                _stmt_stack[-1].append(value_1121)
                                                                value_1122 = _Cell(value_1121)
                                                                _stmt_stack[-1].append(value_1122)
                                                                value_1123 = _roots.keep(_Vector([value_1122], 1))
                                                                local_t2p_l142_7614050236_1123 = _roots.bind(_Cell(value_1123))
                                                            value_1125 = _roots.keep(local_t2p_l142_7614050236_1123)
                                                            value_1126 = value_1125
                                                        value_1127 = _Cell(value_1126)
                                                        _stmt_stack[-1].append(value_1127)
                                                        value_1128 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1128)
                                                        value_1129 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1129)
                                                        value_1130 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1113, value_1115, value_1127, value_1128, value_1129)
                                                        _stmt_stack[-1].append(value_1130)
                                                        value_1131 = _Cell(value_1130)
                                                        _stmt_stack[-1].append(value_1131)
                                                        value_1132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1109, value_1131)
                                                    with _roots.heap.statement_context:
                                                        value_1133 = local_t2p_l141_870182163f_1106
                                                        value_1134 = _Cell(value_1133)
                                                        _stmt_stack[-1].append(value_1134)
                                                        value_1135 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1135)
                                                        value_1136 = _Cell(value_1135)
                                                        _stmt_stack[-1].append(value_1136)
                                                        value_1137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1136)
                                                        _stmt_stack[-1].append(value_1137)
                                                        value_1138 = _Cell(value_1137)
                                                        _stmt_stack[-1].append(value_1138)
                                                        value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1139)
                                                        value_1140 = _Cell(value_1139)
                                                        _stmt_stack[-1].append(value_1140)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1141 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1141)
                                                                value_1142 = _Cell(value_1141)
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1142)
                                                                _stmt_stack[-1].append(value_1143)
                                                                value_1144 = _Cell(value_1143)
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = _Cell("valueType")
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1144, value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = _Cell(value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                value_1148 = _roots.keep(_Vector([value_1147], 1))
                                                                local_t2p_l143_6d81c35155_1148 = _roots.bind(_Cell(value_1148))
                                                            value_1150 = _roots.keep(local_t2p_l143_6d81c35155_1148)
                                                            value_1151 = value_1150
                                                        value_1152 = _Cell(value_1151)
                                                        _stmt_stack[-1].append(value_1152)
                                                        value_1153 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1153)
                                                        value_1154 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1154)
                                                        value_1155 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1138, value_1140, value_1152, value_1153, value_1154)
                                                        _stmt_stack[-1].append(value_1155)
                                                        value_1156 = _Cell(value_1155)
                                                        _stmt_stack[-1].append(value_1156)
                                                        value_1157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1134, value_1156)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1158 = local_t2p_l140_e536a2cffc_1102
                                                                value_1159 = _Cell(value_1158)
                                                                _stmt_stack[-1].append(value_1159)
                                                                value_1160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1159)
                                                                _stmt_stack[-1].append(value_1160)
                                                                value_1161 = _Cell(value_1160)
                                                                _stmt_stack[-1].append(value_1161)
                                                                value_1162 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1162)
                                                                value_1163 = _Cell(value_1162)
                                                                _stmt_stack[-1].append(value_1163)
                                                                value_1164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1163)
                                                                _stmt_stack[-1].append(value_1164)
                                                                value_1165 = _Cell(value_1164)
                                                                _stmt_stack[-1].append(value_1165)
                                                                value_1166 = _Cell("keyType")
                                                                _stmt_stack[-1].append(value_1166)
                                                                value_1167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1165, value_1166)
                                                                _stmt_stack[-1].append(value_1167)
                                                                value_1168 = _Cell(value_1167)
                                                                _stmt_stack[-1].append(value_1168)
                                                                value_1169 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1161, value_1168)
                                                                value_1170 = value_1169
                                                                value_1171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1170,))
                                                                _stmt_stack[-1].append(value_1171)
                                                                local_t2p_l144_afba9a0f90_1171 = value_1171
                                                                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_1171)
                                                            value_1173 = local_t2p_l144_afba9a0f90_1171
                                                            value_1174 = _Cell(value_1173)
                                                            _stmt_stack[-1].append(value_1174)
                                                            value_1175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1174)
                                                            if value_1175:
                                                                value_1177 = local_t2p_l141_870182163f_1106
                                                                value_1178 = _Cell(value_1177)
                                                                _stmt_stack[-1].append(value_1178)
                                                                value_1179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1178)
                                                                _stmt_stack[-1].append(value_1179)
                                                                value_1180 = _Cell(value_1179)
                                                                _stmt_stack[-1].append(value_1180)
                                                                value_1181 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1181)
                                                                value_1182 = _Cell(value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                value_1183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1182)
                                                                _stmt_stack[-1].append(value_1183)
                                                                value_1184 = _Cell(value_1183)
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = _Cell("valueType")
                                                                _stmt_stack[-1].append(value_1185)
                                                                value_1186 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1184, value_1185)
                                                                _stmt_stack[-1].append(value_1186)
                                                                value_1187 = _Cell(value_1186)
                                                                _stmt_stack[-1].append(value_1187)
                                                                value_1188 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1180, value_1187)
                                                                value_1189 = value_1188
                                                                value_1190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1189,))
                                                                _stmt_stack[-1].append(value_1190)
                                                                value_1176 = value_1190
                                                            else:
                                                                value_1191 = local_t2p_l144_afba9a0f90_1171
                                                                value_1176 = value_1191
                                                            value_1192 = _roots.keep(value_1176)
                                                        value_1193 = _Cell(value_1192)
                                                        _stmt_stack[-1].append(value_1193)
                                                        value_1194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1193)
                                                        if value_1194:
                                                            value_1196 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1196)
                                                            value_1195 = value_1196
                                                        else:
                                                            value_1197 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1197)
                                                            value_1198 = _Cell(value_1197)
                                                            _stmt_stack[-1].append(value_1198)
                                                            value_1199 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1199)
                                                            value_1200 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1200)
                                                            value_1201 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1198, value_1199, value_1200)
                                                            _stmt_stack[-1].append(value_1201)
                                                            value_1202 = _Cell(value_1201)
                                                            _stmt_stack[-1].append(value_1202)
                                                            value_1203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1203)
                                                            value_1204 = _Cell(value_1203)
                                                            _stmt_stack[-1].append(value_1204)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1205 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1205)
                                                                    value_1206 = _Cell(value_1205)
                                                                    _stmt_stack[-1].append(value_1206)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1207 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1207)
                                                                            local_t2p_l145_0cd52f4c23_1207 = value_1207
                                                                            _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_1207)
                                                                        with _roots.heap.statement_context:
                                                                            value_1209 = local_t2p_l145_0cd52f4c23_1207
                                                                            value_1210 = _Cell(value_1209)
                                                                            _stmt_stack[-1].append(value_1210)
                                                                            value_1211 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1211)
                                                                            value_1212 = _Cell(value_1211)
                                                                            _stmt_stack[-1].append(value_1212)
                                                                            value_1213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1212)
                                                                            _stmt_stack[-1].append(value_1213)
                                                                            value_1214 = _Cell(value_1213)
                                                                            _stmt_stack[-1].append(value_1214)
                                                                            value_1215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1210, value_1214)
                                                                        with _roots.heap.statement_context:
                                                                            value_1216 = local_t2p_l145_0cd52f4c23_1207
                                                                            value_1217 = _Cell(value_1216)
                                                                            _stmt_stack[-1].append(value_1217)
                                                                            value_1218 = _Cell("keyType")
                                                                            _stmt_stack[-1].append(value_1218)
                                                                            value_1219 = local_t2p_l140_e536a2cffc_1102
                                                                            value_1220 = _Cell(value_1219)
                                                                            _stmt_stack[-1].append(value_1220)
                                                                            value_1221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1220)
                                                                            _stmt_stack[-1].append(value_1221)
                                                                            value_1222 = _Cell(value_1221)
                                                                            _stmt_stack[-1].append(value_1222)
                                                                            value_1223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1217, value_1218, value_1222)
                                                                        with _roots.heap.statement_context:
                                                                            value_1224 = local_t2p_l145_0cd52f4c23_1207
                                                                            value_1225 = _Cell(value_1224)
                                                                            _stmt_stack[-1].append(value_1225)
                                                                            value_1226 = _Cell("valueType")
                                                                            _stmt_stack[-1].append(value_1226)
                                                                            value_1227 = local_t2p_l141_870182163f_1106
                                                                            value_1228 = _Cell(value_1227)
                                                                            _stmt_stack[-1].append(value_1228)
                                                                            value_1229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1228)
                                                                            _stmt_stack[-1].append(value_1229)
                                                                            value_1230 = _Cell(value_1229)
                                                                            _stmt_stack[-1].append(value_1230)
                                                                            value_1231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1225, value_1226, value_1230)
                                                                        value_1232 = local_t2p_l145_0cd52f4c23_1207
                                                                        value_1233 = value_1232
                                                                    value_1234 = _Cell(value_1233)
                                                                    _stmt_stack[-1].append(value_1234)
                                                                    value_1235 = _roots.keep(_Vector([value_1206, value_1234], 2))
                                                                    local_t2p_l146_e0c98ecf34_1235 = _roots.bind(_Cell(value_1235))
                                                                value_1237 = _roots.keep(local_t2p_l146_e0c98ecf34_1235)
                                                                value_1238 = value_1237
                                                            value_1239 = _Cell(value_1238)
                                                            _stmt_stack[-1].append(value_1239)
                                                            value_1240 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1240)
                                                            value_1241 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1241)
                                                            value_1242 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1202, value_1204, value_1239, value_1240, value_1241)
                                                            _stmt_stack[-1].append(value_1242)
                                                            value_1195 = value_1242
                                                        raise _Return(value_1195)
                                        value_1099()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1243 = local_t2p_l87_b8501ed3b0_39
                                    value_1244 = value_1243 <= 5
                                    if value_1244:
                                        def value_1245():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1246 = _Cell("newVal")
                                                        _stmt_stack[-1].append(value_1246)
                                                        value_1247 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1247)
                                                        value_1248 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1246, value_1247)
                                                        _stmt_stack[-1].append(value_1248)
                                                        local_t2p_l147_f90dc91665_1248 = value_1248
                                                        _roots.scopes[-1].append(local_t2p_l147_f90dc91665_1248)
                                                    with _roots.heap.statement_context:
                                                        value_1250 = local_t2p_l147_f90dc91665_1248
                                                        value_1251 = _Cell(value_1250)
                                                        _stmt_stack[-1].append(value_1251)
                                                        value_1252 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1252)
                                                        value_1253 = _Cell(value_1252)
                                                        _stmt_stack[-1].append(value_1253)
                                                        value_1254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1253)
                                                        _stmt_stack[-1].append(value_1254)
                                                        value_1255 = _Cell(value_1254)
                                                        _stmt_stack[-1].append(value_1255)
                                                        value_1256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1256)
                                                        value_1257 = _Cell(value_1256)
                                                        _stmt_stack[-1].append(value_1257)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1258 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1258)
                                                                value_1259 = _Cell(value_1258)
                                                                _stmt_stack[-1].append(value_1259)
                                                                value_1260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1259)
                                                                _stmt_stack[-1].append(value_1260)
                                                                value_1261 = _Cell(value_1260)
                                                                _stmt_stack[-1].append(value_1261)
                                                                value_1262 = _Cell("valueType")
                                                                _stmt_stack[-1].append(value_1262)
                                                                value_1263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1261, value_1262)
                                                                _stmt_stack[-1].append(value_1263)
                                                                value_1264 = _Cell(value_1263)
                                                                _stmt_stack[-1].append(value_1264)
                                                                value_1265 = _roots.keep(_Vector([value_1264], 1))
                                                                local_t2p_l148_6d4368a803_1265 = _roots.bind(_Cell(value_1265))
                                                            value_1267 = _roots.keep(local_t2p_l148_6d4368a803_1265)
                                                            value_1268 = value_1267
                                                        value_1269 = _Cell(value_1268)
                                                        _stmt_stack[-1].append(value_1269)
                                                        value_1270 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1270)
                                                        value_1271 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1271)
                                                        value_1272 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1255, value_1257, value_1269, value_1270, value_1271)
                                                        _stmt_stack[-1].append(value_1272)
                                                        value_1273 = _Cell(value_1272)
                                                        _stmt_stack[-1].append(value_1273)
                                                        value_1274 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1251, value_1273)
                                                    with _roots.heap.statement_context:
                                                        value_1275 = local_t2p_l147_f90dc91665_1248
                                                        value_1276 = _Cell(value_1275)
                                                        _stmt_stack[-1].append(value_1276)
                                                        value_1277 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1276)
                                                        _stmt_stack[-1].append(value_1277)
                                                        value_1278 = _Cell(value_1277)
                                                        _stmt_stack[-1].append(value_1278)
                                                        value_1279 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_1279)
                                                        value_1280 = _Cell(value_1279)
                                                        _stmt_stack[-1].append(value_1280)
                                                        value_1281 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1280)
                                                        _stmt_stack[-1].append(value_1281)
                                                        value_1282 = _Cell(value_1281)
                                                        _stmt_stack[-1].append(value_1282)
                                                        value_1283 = _Cell("valueType")
                                                        _stmt_stack[-1].append(value_1283)
                                                        value_1284 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1282, value_1283)
                                                        _stmt_stack[-1].append(value_1284)
                                                        value_1285 = _Cell(value_1284)
                                                        _stmt_stack[-1].append(value_1285)
                                                        value_1286 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1278, value_1285)
                                                        value_1287 = value_1286
                                                        value_1288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1287,))
                                                        _stmt_stack[-1].append(value_1288)
                                                        value_1289 = _Cell(value_1288)
                                                        _stmt_stack[-1].append(value_1289)
                                                        value_1290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1289)
                                                        if value_1290:
                                                            value_1292 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1292)
                                                            value_1291 = value_1292
                                                        else:
                                                            value_1293 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1293)
                                                            value_1294 = _Cell(value_1293)
                                                            _stmt_stack[-1].append(value_1294)
                                                            value_1295 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1295)
                                                            value_1296 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1296)
                                                            value_1297 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1294, value_1295, value_1296)
                                                            _stmt_stack[-1].append(value_1297)
                                                            value_1298 = _Cell(value_1297)
                                                            _stmt_stack[-1].append(value_1298)
                                                            value_1299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1299)
                                                            value_1300 = _Cell(value_1299)
                                                            _stmt_stack[-1].append(value_1300)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1301 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1301)
                                                                    value_1302 = _Cell(value_1301)
                                                                    _stmt_stack[-1].append(value_1302)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1303 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1303)
                                                                            local_t2p_l149_a3697c3e83_1303 = value_1303
                                                                            _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_1303)
                                                                        with _roots.heap.statement_context:
                                                                            value_1305 = local_t2p_l149_a3697c3e83_1303
                                                                            value_1306 = _Cell(value_1305)
                                                                            _stmt_stack[-1].append(value_1306)
                                                                            value_1307 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1307)
                                                                            value_1308 = _Cell(value_1307)
                                                                            _stmt_stack[-1].append(value_1308)
                                                                            value_1309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1308)
                                                                            _stmt_stack[-1].append(value_1309)
                                                                            value_1310 = _Cell(value_1309)
                                                                            _stmt_stack[-1].append(value_1310)
                                                                            value_1311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1306, value_1310)
                                                                        with _roots.heap.statement_context:
                                                                            value_1312 = local_t2p_l149_a3697c3e83_1303
                                                                            value_1313 = _Cell(value_1312)
                                                                            _stmt_stack[-1].append(value_1313)
                                                                            value_1314 = _Cell("valueType")
                                                                            _stmt_stack[-1].append(value_1314)
                                                                            value_1315 = local_t2p_l147_f90dc91665_1248
                                                                            value_1316 = _Cell(value_1315)
                                                                            _stmt_stack[-1].append(value_1316)
                                                                            value_1317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1316)
                                                                            _stmt_stack[-1].append(value_1317)
                                                                            value_1318 = _Cell(value_1317)
                                                                            _stmt_stack[-1].append(value_1318)
                                                                            value_1319 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1313, value_1314, value_1318)
                                                                        value_1320 = local_t2p_l149_a3697c3e83_1303
                                                                        value_1321 = value_1320
                                                                    value_1322 = _Cell(value_1321)
                                                                    _stmt_stack[-1].append(value_1322)
                                                                    value_1323 = _roots.keep(_Vector([value_1302, value_1322], 2))
                                                                    local_t2p_l150_e87f8ce08f_1323 = _roots.bind(_Cell(value_1323))
                                                                value_1325 = _roots.keep(local_t2p_l150_e87f8ce08f_1323)
                                                                value_1326 = value_1325
                                                            value_1327 = _Cell(value_1326)
                                                            _stmt_stack[-1].append(value_1327)
                                                            value_1328 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1328)
                                                            value_1329 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1329)
                                                            value_1330 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1298, value_1300, value_1327, value_1328, value_1329)
                                                            _stmt_stack[-1].append(value_1330)
                                                            value_1291 = value_1330
                                                        raise _Return(value_1291)
                                        value_1245()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1331 = local_t2p_l87_b8501ed3b0_39
                                    value_1332 = value_1331 <= 6
                                    if value_1332:
                                        def value_1333():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1334 = _Cell("oldOptions")
                                                        _stmt_stack[-1].append(value_1334)
                                                        value_1335 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1335)
                                                        value_1336 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1334, value_1335)
                                                        _stmt_stack[-1].append(value_1336)
                                                        local_t2p_l151_9fc4f6207a_1336 = value_1336
                                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_1336)
                                                    with _roots.heap.statement_context:
                                                        value_1338 = _Cell("changed")
                                                        _stmt_stack[-1].append(value_1338)
                                                        value_1339 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1339)
                                                        value_1340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1338, value_1339)
                                                        _stmt_stack[-1].append(value_1340)
                                                        local_t2p_l152_3241db987f_1340 = _roots.bind(_Cell(value_1340))
                                                    with _roots.heap.statement_context:
                                                        value_1342 = _Cell("newOptions")
                                                        _stmt_stack[-1].append(value_1342)
                                                        value_1343 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1343)
                                                        value_1344 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1342, value_1343)
                                                        _stmt_stack[-1].append(value_1344)
                                                        local_t2p_l153_32630c5be0_1344 = _roots.bind(_Cell(value_1344))
                                                    with _roots.heap.statement_context:
                                                        value_1346 = local_t2p_l151_9fc4f6207a_1336
                                                        value_1347 = _Cell(value_1346)
                                                        _stmt_stack[-1].append(value_1347)
                                                        value_1348 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_1348)
                                                        value_1349 = _Cell(value_1348)
                                                        _stmt_stack[-1].append(value_1349)
                                                        value_1350 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1349)
                                                        _stmt_stack[-1].append(value_1350)
                                                        value_1351 = _Cell(value_1350)
                                                        _stmt_stack[-1].append(value_1351)
                                                        value_1352 = _Cell("options")
                                                        _stmt_stack[-1].append(value_1352)
                                                        value_1353 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1351, value_1352)
                                                        _stmt_stack[-1].append(value_1353)
                                                        value_1354 = _Cell(value_1353)
                                                        _stmt_stack[-1].append(value_1354)
                                                        value_1355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1347, value_1354)
                                                    with _roots.heap.statement_context:
                                                        value_1356 = local_t2p_l152_3241db987f_1340.get()
                                                        _stmt_stack[-1].append(value_1356)
                                                        value_1357 = _Cell(value_1356)
                                                        _stmt_stack[-1].append(value_1357)
                                                        value_1358 = False
                                                        value_1359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1358,))
                                                        _stmt_stack[-1].append(value_1359)
                                                        value_1360 = _Cell(value_1359)
                                                        _stmt_stack[-1].append(value_1360)
                                                        value_1361 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1357, value_1360)
                                                    with _roots.heap.statement_context:
                                                        value_1362 = local_t2p_l153_32630c5be0_1344.get()
                                                        _stmt_stack[-1].append(value_1362)
                                                        value_1363 = _Cell(value_1362)
                                                        _stmt_stack[-1].append(value_1363)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1364 = _Vector([], 0)
                                                                local_t2p_l154_d6377fcd0c_1364 = _roots.bind(_Cell(value_1364))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1366 = _roots.keep(local_t2p_l154_d6377fcd0c_1364)
                                                            value_1367 = value_1366
                                                        value_1368 = _Cell(value_1367)
                                                        _stmt_stack[-1].append(value_1368)
                                                        value_1369 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1368)
                                                        _stmt_stack[-1].append(value_1369)
                                                        value_1370 = _Cell(value_1369)
                                                        _stmt_stack[-1].append(value_1370)
                                                        value_1371 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1363, value_1370)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1372 = local_t2p_l151_9fc4f6207a_1336
                                                                value_1373 = _Cell(value_1372)
                                                                _stmt_stack[-1].append(value_1373)
                                                                value_1374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1373)
                                                                _stmt_stack[-1].append(value_1374)
                                                                value_1375 = _Cell(value_1374)
                                                                _stmt_stack[-1].append(value_1375)
                                                                value_1376 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1375)
                                                                _stmt_stack[-1].append(value_1376)
                                                                local_t2p_l155_a896252f35_1376 = _roots.bind(_Cell(value_1376))
                                                            with _roots.heap.statement_context:
                                                                value_1378 = local_t2p_l155_a896252f35_1376.get()
                                                                _stmt_stack[-1].append(value_1378)
                                                                value_1379 = _Cell(value_1378)
                                                                _stmt_stack[-1].append(value_1379)
                                                                value_1380 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_1380)
                                                                value_1381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1379, value_1380)
                                                                local_t2p_l156_cfe87aebb9_1381 = value_1381
                                                            with _roots.heap.statement_context:
                                                                value_1383 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_1385 = local_t2p_l156_cfe87aebb9_1381
                                                                                    value_1386 = value_1385 >= 0.0
                                                                                    value_1387 = value_1386
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_1387:
                                                                                    break
                                                                                try:
                                                                                    def value_1388():
                                                                                        nonlocal local_t2p_l156_cfe87aebb9_1381, local_t2p_l87_b8501ed3b0_39
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1389 = local_t2p_l155_a896252f35_1376.get()
                                                                                                _stmt_stack[-1].append(value_1389)
                                                                                                value_1390 = _Cell(value_1389)
                                                                                                _stmt_stack[-1].append(value_1390)
                                                                                                value_1391 = local_t2p_l156_cfe87aebb9_1381
                                                                                                value_1392 = _Cell(value_1391)
                                                                                                _stmt_stack[-1].append(value_1392)
                                                                                                value_1393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1390, value_1392)
                                                                                                _stmt_stack[-1].append(value_1393)
                                                                                                local_t2p_l157_50fb04dc1b_1393 = value_1393
                                                                                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_1393)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1395 = _Cell("mapped")
                                                                                                _stmt_stack[-1].append(value_1395)
                                                                                                value_1396 = _Cell(False)
                                                                                                _stmt_stack[-1].append(value_1396)
                                                                                                value_1397 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1395, value_1396)
                                                                                                _stmt_stack[-1].append(value_1397)
                                                                                                local_t2p_l158_d72a5b5a82_1397 = value_1397
                                                                                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_1397)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1399 = local_t2p_l158_d72a5b5a82_1397
                                                                                                value_1400 = _Cell(value_1399)
                                                                                                _stmt_stack[-1].append(value_1400)
                                                                                                value_1401 = local_t2p_l78_74f2c69a00_0.get()
                                                                                                _stmt_stack[-1].append(value_1401)
                                                                                                value_1402 = _Cell(value_1401)
                                                                                                _stmt_stack[-1].append(value_1402)
                                                                                                value_1403 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1402)
                                                                                                _stmt_stack[-1].append(value_1403)
                                                                                                value_1404 = _Cell(value_1403)
                                                                                                _stmt_stack[-1].append(value_1404)
                                                                                                value_1405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                _stmt_stack[-1].append(value_1405)
                                                                                                value_1406 = _Cell(value_1405)
                                                                                                _stmt_stack[-1].append(value_1406)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_1407 = local_t2p_l157_50fb04dc1b_1393
                                                                                                        value_1408 = _Cell(value_1407)
                                                                                                        value_1409 = _Vector([value_1408], 1)
                                                                                                        local_t2p_l159_6525af1b89_1409 = _roots.bind(_Cell(value_1409))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_1411 = _roots.keep(local_t2p_l159_6525af1b89_1409)
                                                                                                    value_1412 = value_1411
                                                                                                value_1413 = _Cell(value_1412)
                                                                                                _stmt_stack[-1].append(value_1413)
                                                                                                value_1414 = _Cell("run")
                                                                                                _stmt_stack[-1].append(value_1414)
                                                                                                value_1415 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_1415)
                                                                                                value_1416 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1404, value_1406, value_1413, value_1414, value_1415)
                                                                                                _stmt_stack[-1].append(value_1416)
                                                                                                value_1417 = _Cell(value_1416)
                                                                                                _stmt_stack[-1].append(value_1417)
                                                                                                value_1418 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1400, value_1417)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1419 = local_t2p_l158_d72a5b5a82_1397
                                                                                                value_1420 = _Cell(value_1419)
                                                                                                _stmt_stack[-1].append(value_1420)
                                                                                                value_1421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1420)
                                                                                                _stmt_stack[-1].append(value_1421)
                                                                                                value_1422 = _Cell(value_1421)
                                                                                                _stmt_stack[-1].append(value_1422)
                                                                                                value_1423 = local_t2p_l157_50fb04dc1b_1393
                                                                                                value_1424 = _Cell(value_1423)
                                                                                                _stmt_stack[-1].append(value_1424)
                                                                                                value_1425 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1422, value_1424)
                                                                                                value_1426 = not (value_1425)
                                                                                                value_1427 = value_1426
                                                                                                value_1428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1427,))
                                                                                                _stmt_stack[-1].append(value_1428)
                                                                                                value_1429 = _Cell(value_1428)
                                                                                                _stmt_stack[-1].append(value_1429)
                                                                                                value_1430 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1429)
                                                                                                if value_1430:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_1431 = True
                                                                                                                    value_1432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1431,))
                                                                                                                    local_t2p_l160_dba3228c45_1432 = value_1432
                                                                                                                    _roots.scopes[-1].append(local_t2p_l160_dba3228c45_1432)
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_1434 = local_t2p_l152_3241db987f_1340.get()
                                                                                                                    _stmt_stack[-1].append(value_1434)
                                                                                                                    value_1435 = _Cell(value_1434)
                                                                                                                    _stmt_stack[-1].append(value_1435)
                                                                                                                    value_1436 = local_t2p_l160_dba3228c45_1432
                                                                                                                    value_1437 = _Cell(value_1436)
                                                                                                                    _stmt_stack[-1].append(value_1437)
                                                                                                                    value_1438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1435, value_1437)
                                                                                                                value_1439 = local_t2p_l160_dba3228c45_1432
                                                                                                                value_1440 = value_1439
                                                                                                            value_1441 = _roots.keep(value_1440)
                                                                                                else:
                                                                                                    pass
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1442 = local_t2p_l153_32630c5be0_1344.get()
                                                                                                        _stmt_stack[-1].append(value_1442)
                                                                                                        value_1443 = _Cell(value_1442)
                                                                                                        _stmt_stack[-1].append(value_1443)
                                                                                                        value_1444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1443)
                                                                                                        _stmt_stack[-1].append(value_1444)
                                                                                                        local_t2p_l161_56399994a4_1444 = value_1444
                                                                                                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_1444)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1446 = local_t2p_l161_56399994a4_1444
                                                                                                        value_1447 = _Cell(value_1446)
                                                                                                        _stmt_stack[-1].append(value_1447)
                                                                                                        value_1448 = "push"
                                                                                                        value_1449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1448,))
                                                                                                        _stmt_stack[-1].append(value_1449)
                                                                                                        value_1450 = _Cell(value_1449)
                                                                                                        _stmt_stack[-1].append(value_1450)
                                                                                                        value_1451 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1447, value_1450)
                                                                                                        _stmt_stack[-1].append(value_1451)
                                                                                                        local_t2p_l162_8080691cd2_1451 = value_1451
                                                                                                        _roots.scopes[-1].append(local_t2p_l162_8080691cd2_1451)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1453 = local_t2p_l161_56399994a4_1444
                                                                                                        value_1454 = _Cell(value_1453)
                                                                                                        _stmt_stack[-1].append(value_1454)
                                                                                                        value_1455 = local_t2p_l162_8080691cd2_1451
                                                                                                        value_1456 = _Cell(value_1455)
                                                                                                        _stmt_stack[-1].append(value_1456)
                                                                                                        value_1457 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1454, value_1456)
                                                                                                        _stmt_stack[-1].append(value_1457)
                                                                                                        local_t2p_l163_2b47db7f96_1457 = value_1457
                                                                                                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_1457)
                                                                                                    value_1459 = local_t2p_l163_2b47db7f96_1457
                                                                                                    value_1460 = _Cell(value_1459)
                                                                                                    _stmt_stack[-1].append(value_1460)
                                                                                                    value_1461 = local_t2p_l161_56399994a4_1444
                                                                                                    value_1462 = _Cell(value_1461)
                                                                                                    _stmt_stack[-1].append(value_1462)
                                                                                                    value_1463 = local_t2p_l162_8080691cd2_1451
                                                                                                    value_1464 = _Cell(value_1463)
                                                                                                    _stmt_stack[-1].append(value_1464)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_1465 = local_t2p_l158_d72a5b5a82_1397
                                                                                                            value_1466 = _Cell(value_1465)
                                                                                                            _stmt_stack[-1].append(value_1466)
                                                                                                            value_1467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1466)
                                                                                                            _stmt_stack[-1].append(value_1467)
                                                                                                            value_1468 = _Cell(value_1467)
                                                                                                            _stmt_stack[-1].append(value_1468)
                                                                                                            value_1469 = _roots.keep(_Vector([value_1468], 1))
                                                                                                            local_t2p_l164_eedf7b2887_1469 = _roots.bind(_Cell(value_1469))
                                                                                                        value_1471 = _roots.keep(local_t2p_l164_eedf7b2887_1469)
                                                                                                        value_1472 = value_1471
                                                                                                    value_1473 = _Cell(value_1472)
                                                                                                    _stmt_stack[-1].append(value_1473)
                                                                                                    value_1474 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1460, value_1462, value_1464, value_1473)
                                                                                                    _stmt_stack[-1].append(value_1474)
                                                                                                    value_1475 = value_1474
                                                                                    value_1388()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    def value_1476():
                                                                                        nonlocal local_t2p_l156_cfe87aebb9_1381, local_t2p_l87_b8501ed3b0_39
                                                                                        with _roots.heap.statement_context:
                                                                                            value_1477 = local_t2p_l155_a896252f35_1376.get()
                                                                                            _stmt_stack[-1].append(value_1477)
                                                                                            value_1478 = _Cell(value_1477)
                                                                                            _stmt_stack[-1].append(value_1478)
                                                                                            value_1479 = local_t2p_l156_cfe87aebb9_1381
                                                                                            value_1480 = value_1479 + 1.0
                                                                                            value_1481 = _Cell(value_1480)
                                                                                            _stmt_stack[-1].append(value_1481)
                                                                                            value_1482 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1478, value_1481)
                                                                                            local_t2p_l156_cfe87aebb9_1381 = value_1482
                                                                                    value_1476()
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_1384:
                                                                        if value_1384.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l165_e9f40e69ab_1482 = _roots.bind(_Cell(value_1384.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_1484 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_1486():
                                                                                                nonlocal local_t2p_l156_cfe87aebb9_1381, local_t2p_l87_b8501ed3b0_39
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1487 = local_t2p_l155_a896252f35_1376.get()
                                                                                                    _stmt_stack[-1].append(value_1487)
                                                                                                    value_1488 = _Cell(value_1487)
                                                                                                    _stmt_stack[-1].append(value_1488)
                                                                                                    value_1489 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1488)
                                                                                            value_1486()
                                                                                        except _Thrown as value_1485:
                                                                                            if value_1485.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l166_17780fbaaa_1489 = _roots.bind(_Cell(value_1485.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_1485:
                                                                                        value_1484 = value_1485
                                                                                    if not isinstance(value_1484, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_1484):
                                                                                                pass
                                                                                        except BaseException as value_1485:
                                                                                            value_1484 = value_1485
                                                                                    if value_1484 is not None:
                                                                                        raise value_1484
                                                                                with _roots.heap.statement_context:
                                                                                    value_1491 = local_t2p_l165_e9f40e69ab_1482.get()
                                                                                    _stmt_stack[-1].append(value_1491)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_1491, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_1384:
                                                                    value_1383 = value_1384
                                                                if not isinstance(value_1383, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_1383):
                                                                            with _roots.heap.statement_context:
                                                                                value_1492 = local_t2p_l155_a896252f35_1376.get()
                                                                                _stmt_stack[-1].append(value_1492)
                                                                                value_1493 = _Cell(value_1492)
                                                                                _stmt_stack[-1].append(value_1493)
                                                                                value_1494 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1493)
                                                                    except BaseException as value_1384:
                                                                        value_1383 = value_1384
                                                                if value_1383 is not None:
                                                                    raise value_1383
                                                    with _roots.heap.statement_context:
                                                        value_1495 = local_t2p_l152_3241db987f_1340.get()
                                                        _stmt_stack[-1].append(value_1495)
                                                        value_1496 = _Cell(value_1495)
                                                        _stmt_stack[-1].append(value_1496)
                                                        value_1497 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1496)
                                                        _stmt_stack[-1].append(value_1497)
                                                        value_1498 = _Cell(value_1497)
                                                        _stmt_stack[-1].append(value_1498)
                                                        value_1499 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1498)
                                                        if value_1499:
                                                            value_1501 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1501)
                                                            value_1502 = _Cell(value_1501)
                                                            _stmt_stack[-1].append(value_1502)
                                                            value_1503 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1503)
                                                            value_1504 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1504)
                                                            value_1505 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1502, value_1503, value_1504)
                                                            _stmt_stack[-1].append(value_1505)
                                                            value_1506 = _Cell(value_1505)
                                                            _stmt_stack[-1].append(value_1506)
                                                            value_1507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1507)
                                                            value_1508 = _Cell(value_1507)
                                                            _stmt_stack[-1].append(value_1508)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1509 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1509)
                                                                    value_1510 = _Cell(value_1509)
                                                                    _stmt_stack[-1].append(value_1510)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1511 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1511)
                                                                            local_t2p_l167_539316a31d_1511 = value_1511
                                                                            _roots.scopes[-1].append(local_t2p_l167_539316a31d_1511)
                                                                        with _roots.heap.statement_context:
                                                                            value_1513 = local_t2p_l167_539316a31d_1511
                                                                            value_1514 = _Cell(value_1513)
                                                                            _stmt_stack[-1].append(value_1514)
                                                                            value_1515 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1515)
                                                                            value_1516 = _Cell(value_1515)
                                                                            _stmt_stack[-1].append(value_1516)
                                                                            value_1517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1516)
                                                                            _stmt_stack[-1].append(value_1517)
                                                                            value_1518 = _Cell(value_1517)
                                                                            _stmt_stack[-1].append(value_1518)
                                                                            value_1519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1514, value_1518)
                                                                        with _roots.heap.statement_context:
                                                                            value_1520 = local_t2p_l167_539316a31d_1511
                                                                            value_1521 = _Cell(value_1520)
                                                                            _stmt_stack[-1].append(value_1521)
                                                                            value_1522 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1522)
                                                                            value_1523 = local_t2p_l153_32630c5be0_1344.get()
                                                                            _stmt_stack[-1].append(value_1523)
                                                                            value_1524 = _Cell(value_1523)
                                                                            _stmt_stack[-1].append(value_1524)
                                                                            value_1525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1524)
                                                                            _stmt_stack[-1].append(value_1525)
                                                                            value_1526 = _Cell(value_1525)
                                                                            _stmt_stack[-1].append(value_1526)
                                                                            value_1527 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1521, value_1522, value_1526)
                                                                        value_1528 = local_t2p_l167_539316a31d_1511
                                                                        value_1529 = value_1528
                                                                    value_1530 = _Cell(value_1529)
                                                                    _stmt_stack[-1].append(value_1530)
                                                                    value_1531 = _roots.keep(_Vector([value_1510, value_1530], 2))
                                                                    local_t2p_l168_b0cb593167_1531 = _roots.bind(_Cell(value_1531))
                                                                value_1533 = _roots.keep(local_t2p_l168_b0cb593167_1531)
                                                                value_1534 = value_1533
                                                            value_1535 = _Cell(value_1534)
                                                            _stmt_stack[-1].append(value_1535)
                                                            value_1536 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1536)
                                                            value_1537 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1537)
                                                            value_1538 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1506, value_1508, value_1535, value_1536, value_1537)
                                                            _stmt_stack[-1].append(value_1538)
                                                            value_1500 = value_1538
                                                        else:
                                                            value_1539 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1539)
                                                            value_1500 = value_1539
                                                        raise _Return(value_1500)
                                        value_1333()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1540 = local_t2p_l87_b8501ed3b0_39
                                    value_1541 = value_1540 <= 7
                                    if value_1541:
                                        def value_1542():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1543 = _Cell("newLeft")
                                                        _stmt_stack[-1].append(value_1543)
                                                        value_1544 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1544)
                                                        value_1545 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1543, value_1544)
                                                        _stmt_stack[-1].append(value_1545)
                                                        local_t2p_l169_cfb1510321_1545 = value_1545
                                                        _roots.scopes[-1].append(local_t2p_l169_cfb1510321_1545)
                                                    with _roots.heap.statement_context:
                                                        value_1547 = _Cell("newRight")
                                                        _stmt_stack[-1].append(value_1547)
                                                        value_1548 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1548)
                                                        value_1549 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1547, value_1548)
                                                        _stmt_stack[-1].append(value_1549)
                                                        local_t2p_l170_ee05324780_1549 = value_1549
                                                        _roots.scopes[-1].append(local_t2p_l170_ee05324780_1549)
                                                    with _roots.heap.statement_context:
                                                        value_1551 = local_t2p_l169_cfb1510321_1545
                                                        value_1552 = _Cell(value_1551)
                                                        _stmt_stack[-1].append(value_1552)
                                                        value_1553 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1553)
                                                        value_1554 = _Cell(value_1553)
                                                        _stmt_stack[-1].append(value_1554)
                                                        value_1555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1554)
                                                        _stmt_stack[-1].append(value_1555)
                                                        value_1556 = _Cell(value_1555)
                                                        _stmt_stack[-1].append(value_1556)
                                                        value_1557 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1557)
                                                        value_1558 = _Cell(value_1557)
                                                        _stmt_stack[-1].append(value_1558)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1559 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1559)
                                                                value_1560 = _Cell(value_1559)
                                                                _stmt_stack[-1].append(value_1560)
                                                                value_1561 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1560)
                                                                _stmt_stack[-1].append(value_1561)
                                                                value_1562 = _Cell(value_1561)
                                                                _stmt_stack[-1].append(value_1562)
                                                                value_1563 = _Cell("left")
                                                                _stmt_stack[-1].append(value_1563)
                                                                value_1564 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1562, value_1563)
                                                                _stmt_stack[-1].append(value_1564)
                                                                value_1565 = _Cell(value_1564)
                                                                _stmt_stack[-1].append(value_1565)
                                                                value_1566 = _roots.keep(_Vector([value_1565], 1))
                                                                local_t2p_l171_a234491217_1566 = _roots.bind(_Cell(value_1566))
                                                            value_1568 = _roots.keep(local_t2p_l171_a234491217_1566)
                                                            value_1569 = value_1568
                                                        value_1570 = _Cell(value_1569)
                                                        _stmt_stack[-1].append(value_1570)
                                                        value_1571 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1571)
                                                        value_1572 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1572)
                                                        value_1573 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1556, value_1558, value_1570, value_1571, value_1572)
                                                        _stmt_stack[-1].append(value_1573)
                                                        value_1574 = _Cell(value_1573)
                                                        _stmt_stack[-1].append(value_1574)
                                                        value_1575 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1552, value_1574)
                                                    with _roots.heap.statement_context:
                                                        value_1576 = local_t2p_l170_ee05324780_1549
                                                        value_1577 = _Cell(value_1576)
                                                        _stmt_stack[-1].append(value_1577)
                                                        value_1578 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1578)
                                                        value_1579 = _Cell(value_1578)
                                                        _stmt_stack[-1].append(value_1579)
                                                        value_1580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1579)
                                                        _stmt_stack[-1].append(value_1580)
                                                        value_1581 = _Cell(value_1580)
                                                        _stmt_stack[-1].append(value_1581)
                                                        value_1582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1582)
                                                        value_1583 = _Cell(value_1582)
                                                        _stmt_stack[-1].append(value_1583)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1584 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1584)
                                                                value_1585 = _Cell(value_1584)
                                                                _stmt_stack[-1].append(value_1585)
                                                                value_1586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1585)
                                                                _stmt_stack[-1].append(value_1586)
                                                                value_1587 = _Cell(value_1586)
                                                                _stmt_stack[-1].append(value_1587)
                                                                value_1588 = _Cell("right")
                                                                _stmt_stack[-1].append(value_1588)
                                                                value_1589 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1587, value_1588)
                                                                _stmt_stack[-1].append(value_1589)
                                                                value_1590 = _Cell(value_1589)
                                                                _stmt_stack[-1].append(value_1590)
                                                                value_1591 = _roots.keep(_Vector([value_1590], 1))
                                                                local_t2p_l172_329f1406cf_1591 = _roots.bind(_Cell(value_1591))
                                                            value_1593 = _roots.keep(local_t2p_l172_329f1406cf_1591)
                                                            value_1594 = value_1593
                                                        value_1595 = _Cell(value_1594)
                                                        _stmt_stack[-1].append(value_1595)
                                                        value_1596 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1596)
                                                        value_1597 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1597)
                                                        value_1598 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1581, value_1583, value_1595, value_1596, value_1597)
                                                        _stmt_stack[-1].append(value_1598)
                                                        value_1599 = _Cell(value_1598)
                                                        _stmt_stack[-1].append(value_1599)
                                                        value_1600 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1577, value_1599)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1601 = local_t2p_l169_cfb1510321_1545
                                                                value_1602 = _Cell(value_1601)
                                                                _stmt_stack[-1].append(value_1602)
                                                                value_1603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1602)
                                                                _stmt_stack[-1].append(value_1603)
                                                                value_1604 = _Cell(value_1603)
                                                                _stmt_stack[-1].append(value_1604)
                                                                value_1605 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1605)
                                                                value_1606 = _Cell(value_1605)
                                                                _stmt_stack[-1].append(value_1606)
                                                                value_1607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1606)
                                                                _stmt_stack[-1].append(value_1607)
                                                                value_1608 = _Cell(value_1607)
                                                                _stmt_stack[-1].append(value_1608)
                                                                value_1609 = _Cell("left")
                                                                _stmt_stack[-1].append(value_1609)
                                                                value_1610 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1608, value_1609)
                                                                _stmt_stack[-1].append(value_1610)
                                                                value_1611 = _Cell(value_1610)
                                                                _stmt_stack[-1].append(value_1611)
                                                                value_1612 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1604, value_1611)
                                                                value_1613 = value_1612
                                                                value_1614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1613,))
                                                                _stmt_stack[-1].append(value_1614)
                                                                local_t2p_l173_06567c6827_1614 = value_1614
                                                                _roots.scopes[-1].append(local_t2p_l173_06567c6827_1614)
                                                            value_1616 = local_t2p_l173_06567c6827_1614
                                                            value_1617 = _Cell(value_1616)
                                                            _stmt_stack[-1].append(value_1617)
                                                            value_1618 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1617)
                                                            if value_1618:
                                                                value_1620 = local_t2p_l170_ee05324780_1549
                                                                value_1621 = _Cell(value_1620)
                                                                _stmt_stack[-1].append(value_1621)
                                                                value_1622 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1621)
                                                                _stmt_stack[-1].append(value_1622)
                                                                value_1623 = _Cell(value_1622)
                                                                _stmt_stack[-1].append(value_1623)
                                                                value_1624 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1624)
                                                                value_1625 = _Cell(value_1624)
                                                                _stmt_stack[-1].append(value_1625)
                                                                value_1626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1625)
                                                                _stmt_stack[-1].append(value_1626)
                                                                value_1627 = _Cell(value_1626)
                                                                _stmt_stack[-1].append(value_1627)
                                                                value_1628 = _Cell("right")
                                                                _stmt_stack[-1].append(value_1628)
                                                                value_1629 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1627, value_1628)
                                                                _stmt_stack[-1].append(value_1629)
                                                                value_1630 = _Cell(value_1629)
                                                                _stmt_stack[-1].append(value_1630)
                                                                value_1631 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1623, value_1630)
                                                                value_1632 = value_1631
                                                                value_1633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1632,))
                                                                _stmt_stack[-1].append(value_1633)
                                                                value_1619 = value_1633
                                                            else:
                                                                value_1634 = local_t2p_l173_06567c6827_1614
                                                                value_1619 = value_1634
                                                            value_1635 = _roots.keep(value_1619)
                                                        value_1636 = _Cell(value_1635)
                                                        _stmt_stack[-1].append(value_1636)
                                                        value_1637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1636)
                                                        if value_1637:
                                                            value_1639 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1639)
                                                            value_1638 = value_1639
                                                        else:
                                                            value_1640 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1640)
                                                            value_1641 = _Cell(value_1640)
                                                            _stmt_stack[-1].append(value_1641)
                                                            value_1642 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1642)
                                                            value_1643 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1643)
                                                            value_1644 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1641, value_1642, value_1643)
                                                            _stmt_stack[-1].append(value_1644)
                                                            value_1645 = _Cell(value_1644)
                                                            _stmt_stack[-1].append(value_1645)
                                                            value_1646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1646)
                                                            value_1647 = _Cell(value_1646)
                                                            _stmt_stack[-1].append(value_1647)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1648 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1648)
                                                                    value_1649 = _Cell(value_1648)
                                                                    _stmt_stack[-1].append(value_1649)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1650 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1650)
                                                                            local_t2p_l174_40543aba3e_1650 = value_1650
                                                                            _roots.scopes[-1].append(local_t2p_l174_40543aba3e_1650)
                                                                        with _roots.heap.statement_context:
                                                                            value_1652 = local_t2p_l174_40543aba3e_1650
                                                                            value_1653 = _Cell(value_1652)
                                                                            _stmt_stack[-1].append(value_1653)
                                                                            value_1654 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1654)
                                                                            value_1655 = _Cell(value_1654)
                                                                            _stmt_stack[-1].append(value_1655)
                                                                            value_1656 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1655)
                                                                            _stmt_stack[-1].append(value_1656)
                                                                            value_1657 = _Cell(value_1656)
                                                                            _stmt_stack[-1].append(value_1657)
                                                                            value_1658 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1653, value_1657)
                                                                        with _roots.heap.statement_context:
                                                                            value_1659 = local_t2p_l174_40543aba3e_1650
                                                                            value_1660 = _Cell(value_1659)
                                                                            _stmt_stack[-1].append(value_1660)
                                                                            value_1661 = _Cell("left")
                                                                            _stmt_stack[-1].append(value_1661)
                                                                            value_1662 = local_t2p_l169_cfb1510321_1545
                                                                            value_1663 = _Cell(value_1662)
                                                                            _stmt_stack[-1].append(value_1663)
                                                                            value_1664 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1663)
                                                                            _stmt_stack[-1].append(value_1664)
                                                                            value_1665 = _Cell(value_1664)
                                                                            _stmt_stack[-1].append(value_1665)
                                                                            value_1666 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1660, value_1661, value_1665)
                                                                        with _roots.heap.statement_context:
                                                                            value_1667 = local_t2p_l174_40543aba3e_1650
                                                                            value_1668 = _Cell(value_1667)
                                                                            _stmt_stack[-1].append(value_1668)
                                                                            value_1669 = _Cell("right")
                                                                            _stmt_stack[-1].append(value_1669)
                                                                            value_1670 = local_t2p_l170_ee05324780_1549
                                                                            value_1671 = _Cell(value_1670)
                                                                            _stmt_stack[-1].append(value_1671)
                                                                            value_1672 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1671)
                                                                            _stmt_stack[-1].append(value_1672)
                                                                            value_1673 = _Cell(value_1672)
                                                                            _stmt_stack[-1].append(value_1673)
                                                                            value_1674 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1668, value_1669, value_1673)
                                                                        value_1675 = local_t2p_l174_40543aba3e_1650
                                                                        value_1676 = value_1675
                                                                    value_1677 = _Cell(value_1676)
                                                                    _stmt_stack[-1].append(value_1677)
                                                                    value_1678 = _roots.keep(_Vector([value_1649, value_1677], 2))
                                                                    local_t2p_l175_9a4619eb6b_1678 = _roots.bind(_Cell(value_1678))
                                                                value_1680 = _roots.keep(local_t2p_l175_9a4619eb6b_1678)
                                                                value_1681 = value_1680
                                                            value_1682 = _Cell(value_1681)
                                                            _stmt_stack[-1].append(value_1682)
                                                            value_1683 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1683)
                                                            value_1684 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1684)
                                                            value_1685 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1645, value_1647, value_1682, value_1683, value_1684)
                                                            _stmt_stack[-1].append(value_1685)
                                                            value_1638 = value_1685
                                                        raise _Return(value_1638)
                                        value_1542()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1686 = local_t2p_l87_b8501ed3b0_39
                                    value_1687 = value_1686 <= 8
                                    if value_1687:
                                        pass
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
                                    value_1688 = local_t2p_l87_b8501ed3b0_39
                                    value_1689 = value_1688 <= 9
                                    if value_1689:
                                        pass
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
                                    value_1690 = local_t2p_l87_b8501ed3b0_39
                                    value_1691 = value_1690 <= 10
                                    if value_1691:
                                        pass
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
                                    value_1692 = local_t2p_l87_b8501ed3b0_39
                                    value_1693 = value_1692 <= 11
                                    if value_1693:
                                        pass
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
                                    value_1694 = local_t2p_l87_b8501ed3b0_39
                                    value_1695 = value_1694 <= 12
                                    if value_1695:
                                        pass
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
                                    value_1696 = local_t2p_l87_b8501ed3b0_39
                                    value_1697 = value_1696 <= 13
                                    if value_1697:
                                        pass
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
                                    value_1698 = local_t2p_l87_b8501ed3b0_39
                                    value_1699 = value_1698 <= 14
                                    if value_1699:
                                        pass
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
                                    value_1700 = local_t2p_l87_b8501ed3b0_39
                                    value_1701 = value_1700 <= 15
                                    if value_1701:
                                        pass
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
                                    value_1702 = local_t2p_l87_b8501ed3b0_39
                                    value_1703 = value_1702 <= 16
                                    if value_1703:
                                        def value_1704():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1705 = _Cell("newInner")
                                                        _stmt_stack[-1].append(value_1705)
                                                        value_1706 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1706)
                                                        value_1707 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1705, value_1706)
                                                        _stmt_stack[-1].append(value_1707)
                                                        local_t2p_l176_e12fe5541c_1707 = value_1707
                                                        _roots.scopes[-1].append(local_t2p_l176_e12fe5541c_1707)
                                                    with _roots.heap.statement_context:
                                                        value_1709 = local_t2p_l176_e12fe5541c_1707
                                                        value_1710 = _Cell(value_1709)
                                                        _stmt_stack[-1].append(value_1710)
                                                        value_1711 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1711)
                                                        value_1712 = _Cell(value_1711)
                                                        _stmt_stack[-1].append(value_1712)
                                                        value_1713 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1712)
                                                        _stmt_stack[-1].append(value_1713)
                                                        value_1714 = _Cell(value_1713)
                                                        _stmt_stack[-1].append(value_1714)
                                                        value_1715 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1715)
                                                        value_1716 = _Cell(value_1715)
                                                        _stmt_stack[-1].append(value_1716)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1717 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1717)
                                                                value_1718 = _Cell(value_1717)
                                                                _stmt_stack[-1].append(value_1718)
                                                                value_1719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1718)
                                                                _stmt_stack[-1].append(value_1719)
                                                                value_1720 = _Cell(value_1719)
                                                                _stmt_stack[-1].append(value_1720)
                                                                value_1721 = _Cell("innerType")
                                                                _stmt_stack[-1].append(value_1721)
                                                                value_1722 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1720, value_1721)
                                                                _stmt_stack[-1].append(value_1722)
                                                                value_1723 = _Cell(value_1722)
                                                                _stmt_stack[-1].append(value_1723)
                                                                value_1724 = _roots.keep(_Vector([value_1723], 1))
                                                                local_t2p_l177_6943ff4e80_1724 = _roots.bind(_Cell(value_1724))
                                                            value_1726 = _roots.keep(local_t2p_l177_6943ff4e80_1724)
                                                            value_1727 = value_1726
                                                        value_1728 = _Cell(value_1727)
                                                        _stmt_stack[-1].append(value_1728)
                                                        value_1729 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1729)
                                                        value_1730 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1730)
                                                        value_1731 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1714, value_1716, value_1728, value_1729, value_1730)
                                                        _stmt_stack[-1].append(value_1731)
                                                        value_1732 = _Cell(value_1731)
                                                        _stmt_stack[-1].append(value_1732)
                                                        value_1733 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1710, value_1732)
                                                    with _roots.heap.statement_context:
                                                        value_1734 = local_t2p_l176_e12fe5541c_1707
                                                        value_1735 = _Cell(value_1734)
                                                        _stmt_stack[-1].append(value_1735)
                                                        value_1736 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1735)
                                                        _stmt_stack[-1].append(value_1736)
                                                        value_1737 = _Cell(value_1736)
                                                        _stmt_stack[-1].append(value_1737)
                                                        value_1738 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_1738)
                                                        value_1739 = _Cell(value_1738)
                                                        _stmt_stack[-1].append(value_1739)
                                                        value_1740 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1739)
                                                        _stmt_stack[-1].append(value_1740)
                                                        value_1741 = _Cell(value_1740)
                                                        _stmt_stack[-1].append(value_1741)
                                                        value_1742 = _Cell("innerType")
                                                        _stmt_stack[-1].append(value_1742)
                                                        value_1743 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1741, value_1742)
                                                        _stmt_stack[-1].append(value_1743)
                                                        value_1744 = _Cell(value_1743)
                                                        _stmt_stack[-1].append(value_1744)
                                                        value_1745 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1737, value_1744)
                                                        value_1746 = value_1745
                                                        value_1747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1746,))
                                                        _stmt_stack[-1].append(value_1747)
                                                        value_1748 = _Cell(value_1747)
                                                        _stmt_stack[-1].append(value_1748)
                                                        value_1749 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1748)
                                                        if value_1749:
                                                            value_1751 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1751)
                                                            value_1750 = value_1751
                                                        else:
                                                            value_1752 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1752)
                                                            value_1753 = _Cell(value_1752)
                                                            _stmt_stack[-1].append(value_1753)
                                                            value_1754 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1754)
                                                            value_1755 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1755)
                                                            value_1756 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1753, value_1754, value_1755)
                                                            _stmt_stack[-1].append(value_1756)
                                                            value_1757 = _Cell(value_1756)
                                                            _stmt_stack[-1].append(value_1757)
                                                            value_1758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1758)
                                                            value_1759 = _Cell(value_1758)
                                                            _stmt_stack[-1].append(value_1759)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1760 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1760)
                                                                    value_1761 = _Cell(value_1760)
                                                                    _stmt_stack[-1].append(value_1761)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1762 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1762)
                                                                            local_t2p_l178_3fae759af4_1762 = value_1762
                                                                            _roots.scopes[-1].append(local_t2p_l178_3fae759af4_1762)
                                                                        with _roots.heap.statement_context:
                                                                            value_1764 = local_t2p_l178_3fae759af4_1762
                                                                            value_1765 = _Cell(value_1764)
                                                                            _stmt_stack[-1].append(value_1765)
                                                                            value_1766 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1766)
                                                                            value_1767 = _Cell(value_1766)
                                                                            _stmt_stack[-1].append(value_1767)
                                                                            value_1768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1767)
                                                                            _stmt_stack[-1].append(value_1768)
                                                                            value_1769 = _Cell(value_1768)
                                                                            _stmt_stack[-1].append(value_1769)
                                                                            value_1770 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1765, value_1769)
                                                                        with _roots.heap.statement_context:
                                                                            value_1771 = local_t2p_l178_3fae759af4_1762
                                                                            value_1772 = _Cell(value_1771)
                                                                            _stmt_stack[-1].append(value_1772)
                                                                            value_1773 = _Cell("innerType")
                                                                            _stmt_stack[-1].append(value_1773)
                                                                            value_1774 = local_t2p_l176_e12fe5541c_1707
                                                                            value_1775 = _Cell(value_1774)
                                                                            _stmt_stack[-1].append(value_1775)
                                                                            value_1776 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1775)
                                                                            _stmt_stack[-1].append(value_1776)
                                                                            value_1777 = _Cell(value_1776)
                                                                            _stmt_stack[-1].append(value_1777)
                                                                            value_1778 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1772, value_1773, value_1777)
                                                                        value_1779 = local_t2p_l178_3fae759af4_1762
                                                                        value_1780 = value_1779
                                                                    value_1781 = _Cell(value_1780)
                                                                    _stmt_stack[-1].append(value_1781)
                                                                    value_1782 = _roots.keep(_Vector([value_1761, value_1781], 2))
                                                                    local_t2p_l179_3f91bb9e57_1782 = _roots.bind(_Cell(value_1782))
                                                                value_1784 = _roots.keep(local_t2p_l179_3f91bb9e57_1782)
                                                                value_1785 = value_1784
                                                            value_1786 = _Cell(value_1785)
                                                            _stmt_stack[-1].append(value_1786)
                                                            value_1787 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1787)
                                                            value_1788 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1788)
                                                            value_1789 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1757, value_1759, value_1786, value_1787, value_1788)
                                                            _stmt_stack[-1].append(value_1789)
                                                            value_1750 = value_1789
                                                        raise _Return(value_1750)
                                        value_1704()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1790 = local_t2p_l87_b8501ed3b0_39
                                    value_1791 = value_1790 <= 17
                                    if value_1791:
                                        def value_1792():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1793 = _Cell("newIn")
                                                        _stmt_stack[-1].append(value_1793)
                                                        value_1794 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1794)
                                                        value_1795 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1793, value_1794)
                                                        _stmt_stack[-1].append(value_1795)
                                                        local_t2p_l180_1b5db7117d_1795 = value_1795
                                                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_1795)
                                                    with _roots.heap.statement_context:
                                                        value_1797 = _Cell("newOut")
                                                        _stmt_stack[-1].append(value_1797)
                                                        value_1798 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1798)
                                                        value_1799 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1797, value_1798)
                                                        _stmt_stack[-1].append(value_1799)
                                                        local_t2p_l181_d33c509333_1799 = value_1799
                                                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_1799)
                                                    with _roots.heap.statement_context:
                                                        value_1801 = local_t2p_l180_1b5db7117d_1795
                                                        value_1802 = _Cell(value_1801)
                                                        _stmt_stack[-1].append(value_1802)
                                                        value_1803 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1803)
                                                        value_1804 = _Cell(value_1803)
                                                        _stmt_stack[-1].append(value_1804)
                                                        value_1805 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1804)
                                                        _stmt_stack[-1].append(value_1805)
                                                        value_1806 = _Cell(value_1805)
                                                        _stmt_stack[-1].append(value_1806)
                                                        value_1807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1807)
                                                        value_1808 = _Cell(value_1807)
                                                        _stmt_stack[-1].append(value_1808)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1809 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1809)
                                                                value_1810 = _Cell(value_1809)
                                                                _stmt_stack[-1].append(value_1810)
                                                                value_1811 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1810)
                                                                _stmt_stack[-1].append(value_1811)
                                                                value_1812 = _Cell(value_1811)
                                                                _stmt_stack[-1].append(value_1812)
                                                                value_1813 = _Cell("in")
                                                                _stmt_stack[-1].append(value_1813)
                                                                value_1814 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1812, value_1813)
                                                                _stmt_stack[-1].append(value_1814)
                                                                value_1815 = _Cell(value_1814)
                                                                _stmt_stack[-1].append(value_1815)
                                                                value_1816 = _roots.keep(_Vector([value_1815], 1))
                                                                local_t2p_l182_cadb927072_1816 = _roots.bind(_Cell(value_1816))
                                                            value_1818 = _roots.keep(local_t2p_l182_cadb927072_1816)
                                                            value_1819 = value_1818
                                                        value_1820 = _Cell(value_1819)
                                                        _stmt_stack[-1].append(value_1820)
                                                        value_1821 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1821)
                                                        value_1822 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1822)
                                                        value_1823 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1806, value_1808, value_1820, value_1821, value_1822)
                                                        _stmt_stack[-1].append(value_1823)
                                                        value_1824 = _Cell(value_1823)
                                                        _stmt_stack[-1].append(value_1824)
                                                        value_1825 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1802, value_1824)
                                                    with _roots.heap.statement_context:
                                                        value_1826 = local_t2p_l181_d33c509333_1799
                                                        value_1827 = _Cell(value_1826)
                                                        _stmt_stack[-1].append(value_1827)
                                                        value_1828 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1828)
                                                        value_1829 = _Cell(value_1828)
                                                        _stmt_stack[-1].append(value_1829)
                                                        value_1830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1829)
                                                        _stmt_stack[-1].append(value_1830)
                                                        value_1831 = _Cell(value_1830)
                                                        _stmt_stack[-1].append(value_1831)
                                                        value_1832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1832)
                                                        value_1833 = _Cell(value_1832)
                                                        _stmt_stack[-1].append(value_1833)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1834 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1834)
                                                                value_1835 = _Cell(value_1834)
                                                                _stmt_stack[-1].append(value_1835)
                                                                value_1836 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1835)
                                                                _stmt_stack[-1].append(value_1836)
                                                                value_1837 = _Cell(value_1836)
                                                                _stmt_stack[-1].append(value_1837)
                                                                value_1838 = _Cell("out")
                                                                _stmt_stack[-1].append(value_1838)
                                                                value_1839 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1837, value_1838)
                                                                _stmt_stack[-1].append(value_1839)
                                                                value_1840 = _Cell(value_1839)
                                                                _stmt_stack[-1].append(value_1840)
                                                                value_1841 = _roots.keep(_Vector([value_1840], 1))
                                                                local_t2p_l183_c8ce4b4dfb_1841 = _roots.bind(_Cell(value_1841))
                                                            value_1843 = _roots.keep(local_t2p_l183_c8ce4b4dfb_1841)
                                                            value_1844 = value_1843
                                                        value_1845 = _Cell(value_1844)
                                                        _stmt_stack[-1].append(value_1845)
                                                        value_1846 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1846)
                                                        value_1847 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1847)
                                                        value_1848 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1831, value_1833, value_1845, value_1846, value_1847)
                                                        _stmt_stack[-1].append(value_1848)
                                                        value_1849 = _Cell(value_1848)
                                                        _stmt_stack[-1].append(value_1849)
                                                        value_1850 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1827, value_1849)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1851 = local_t2p_l180_1b5db7117d_1795
                                                                value_1852 = _Cell(value_1851)
                                                                _stmt_stack[-1].append(value_1852)
                                                                value_1853 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1852)
                                                                _stmt_stack[-1].append(value_1853)
                                                                value_1854 = _Cell(value_1853)
                                                                _stmt_stack[-1].append(value_1854)
                                                                value_1855 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1855)
                                                                value_1856 = _Cell(value_1855)
                                                                _stmt_stack[-1].append(value_1856)
                                                                value_1857 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1856)
                                                                _stmt_stack[-1].append(value_1857)
                                                                value_1858 = _Cell(value_1857)
                                                                _stmt_stack[-1].append(value_1858)
                                                                value_1859 = _Cell("in")
                                                                _stmt_stack[-1].append(value_1859)
                                                                value_1860 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1858, value_1859)
                                                                _stmt_stack[-1].append(value_1860)
                                                                value_1861 = _Cell(value_1860)
                                                                _stmt_stack[-1].append(value_1861)
                                                                value_1862 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1854, value_1861)
                                                                value_1863 = value_1862
                                                                value_1864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1863,))
                                                                _stmt_stack[-1].append(value_1864)
                                                                local_t2p_l184_b59a86a168_1864 = value_1864
                                                                _roots.scopes[-1].append(local_t2p_l184_b59a86a168_1864)
                                                            value_1866 = local_t2p_l184_b59a86a168_1864
                                                            value_1867 = _Cell(value_1866)
                                                            _stmt_stack[-1].append(value_1867)
                                                            value_1868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1867)
                                                            if value_1868:
                                                                value_1870 = local_t2p_l181_d33c509333_1799
                                                                value_1871 = _Cell(value_1870)
                                                                _stmt_stack[-1].append(value_1871)
                                                                value_1872 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1871)
                                                                _stmt_stack[-1].append(value_1872)
                                                                value_1873 = _Cell(value_1872)
                                                                _stmt_stack[-1].append(value_1873)
                                                                value_1874 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1874)
                                                                value_1875 = _Cell(value_1874)
                                                                _stmt_stack[-1].append(value_1875)
                                                                value_1876 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1875)
                                                                _stmt_stack[-1].append(value_1876)
                                                                value_1877 = _Cell(value_1876)
                                                                _stmt_stack[-1].append(value_1877)
                                                                value_1878 = _Cell("out")
                                                                _stmt_stack[-1].append(value_1878)
                                                                value_1879 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1877, value_1878)
                                                                _stmt_stack[-1].append(value_1879)
                                                                value_1880 = _Cell(value_1879)
                                                                _stmt_stack[-1].append(value_1880)
                                                                value_1881 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1873, value_1880)
                                                                value_1882 = value_1881
                                                                value_1883 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1882,))
                                                                _stmt_stack[-1].append(value_1883)
                                                                value_1869 = value_1883
                                                            else:
                                                                value_1884 = local_t2p_l184_b59a86a168_1864
                                                                value_1869 = value_1884
                                                            value_1885 = _roots.keep(value_1869)
                                                        value_1886 = _Cell(value_1885)
                                                        _stmt_stack[-1].append(value_1886)
                                                        value_1887 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1886)
                                                        if value_1887:
                                                            value_1889 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_1889)
                                                            value_1888 = value_1889
                                                        else:
                                                            value_1890 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1890)
                                                            value_1891 = _Cell(value_1890)
                                                            _stmt_stack[-1].append(value_1891)
                                                            value_1892 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1892)
                                                            value_1893 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1893)
                                                            value_1894 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1891, value_1892, value_1893)
                                                            _stmt_stack[-1].append(value_1894)
                                                            value_1895 = _Cell(value_1894)
                                                            _stmt_stack[-1].append(value_1895)
                                                            value_1896 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1896)
                                                            value_1897 = _Cell(value_1896)
                                                            _stmt_stack[-1].append(value_1897)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1898 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_1898)
                                                                    value_1899 = _Cell(value_1898)
                                                                    _stmt_stack[-1].append(value_1899)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1900 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_1900)
                                                                            local_t2p_l185_cf50a3ed13_1900 = value_1900
                                                                            _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_1900)
                                                                        with _roots.heap.statement_context:
                                                                            value_1902 = local_t2p_l185_cf50a3ed13_1900
                                                                            value_1903 = _Cell(value_1902)
                                                                            _stmt_stack[-1].append(value_1903)
                                                                            value_1904 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_1904)
                                                                            value_1905 = _Cell(value_1904)
                                                                            _stmt_stack[-1].append(value_1905)
                                                                            value_1906 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1905)
                                                                            _stmt_stack[-1].append(value_1906)
                                                                            value_1907 = _Cell(value_1906)
                                                                            _stmt_stack[-1].append(value_1907)
                                                                            value_1908 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_1903, value_1907)
                                                                        with _roots.heap.statement_context:
                                                                            value_1909 = local_t2p_l185_cf50a3ed13_1900
                                                                            value_1910 = _Cell(value_1909)
                                                                            _stmt_stack[-1].append(value_1910)
                                                                            value_1911 = _Cell("in")
                                                                            _stmt_stack[-1].append(value_1911)
                                                                            value_1912 = local_t2p_l180_1b5db7117d_1795
                                                                            value_1913 = _Cell(value_1912)
                                                                            _stmt_stack[-1].append(value_1913)
                                                                            value_1914 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1913)
                                                                            _stmt_stack[-1].append(value_1914)
                                                                            value_1915 = _Cell(value_1914)
                                                                            _stmt_stack[-1].append(value_1915)
                                                                            value_1916 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1910, value_1911, value_1915)
                                                                        with _roots.heap.statement_context:
                                                                            value_1917 = local_t2p_l185_cf50a3ed13_1900
                                                                            value_1918 = _Cell(value_1917)
                                                                            _stmt_stack[-1].append(value_1918)
                                                                            value_1919 = _Cell("out")
                                                                            _stmt_stack[-1].append(value_1919)
                                                                            value_1920 = local_t2p_l181_d33c509333_1799
                                                                            value_1921 = _Cell(value_1920)
                                                                            _stmt_stack[-1].append(value_1921)
                                                                            value_1922 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1921)
                                                                            _stmt_stack[-1].append(value_1922)
                                                                            value_1923 = _Cell(value_1922)
                                                                            _stmt_stack[-1].append(value_1923)
                                                                            value_1924 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1918, value_1919, value_1923)
                                                                        value_1925 = local_t2p_l185_cf50a3ed13_1900
                                                                        value_1926 = value_1925
                                                                    value_1927 = _Cell(value_1926)
                                                                    _stmt_stack[-1].append(value_1927)
                                                                    value_1928 = _roots.keep(_Vector([value_1899, value_1927], 2))
                                                                    local_t2p_l186_9ff616a9ae_1928 = _roots.bind(_Cell(value_1928))
                                                                value_1930 = _roots.keep(local_t2p_l186_9ff616a9ae_1928)
                                                                value_1931 = value_1930
                                                            value_1932 = _Cell(value_1931)
                                                            _stmt_stack[-1].append(value_1932)
                                                            value_1933 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_1933)
                                                            value_1934 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1934)
                                                            value_1935 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1895, value_1897, value_1932, value_1933, value_1934)
                                                            _stmt_stack[-1].append(value_1935)
                                                            value_1888 = value_1935
                                                        raise _Return(value_1888)
                                        value_1792()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1936 = local_t2p_l87_b8501ed3b0_39
                                    value_1937 = value_1936 <= 18
                                    if value_1937:
                                        def value_1938():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1939 = _Cell("newInput")
                                                        _stmt_stack[-1].append(value_1939)
                                                        value_1940 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1940)
                                                        value_1941 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1939, value_1940)
                                                        _stmt_stack[-1].append(value_1941)
                                                        local_t2p_l187_a8ac76b31e_1941 = value_1941
                                                        _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_1941)
                                                    with _roots.heap.statement_context:
                                                        value_1943 = _Cell("newOutput")
                                                        _stmt_stack[-1].append(value_1943)
                                                        value_1944 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1944)
                                                        value_1945 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1943, value_1944)
                                                        _stmt_stack[-1].append(value_1945)
                                                        local_t2p_l188_42f5e9db0d_1945 = value_1945
                                                        _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_1945)
                                                    with _roots.heap.statement_context:
                                                        value_1947 = local_t2p_l187_a8ac76b31e_1941
                                                        value_1948 = _Cell(value_1947)
                                                        _stmt_stack[-1].append(value_1948)
                                                        value_1949 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1949)
                                                        value_1950 = _Cell(value_1949)
                                                        _stmt_stack[-1].append(value_1950)
                                                        value_1951 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1950)
                                                        _stmt_stack[-1].append(value_1951)
                                                        value_1952 = _Cell(value_1951)
                                                        _stmt_stack[-1].append(value_1952)
                                                        value_1953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1953)
                                                        value_1954 = _Cell(value_1953)
                                                        _stmt_stack[-1].append(value_1954)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1955 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1955)
                                                                value_1956 = _Cell(value_1955)
                                                                _stmt_stack[-1].append(value_1956)
                                                                value_1957 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1956)
                                                                _stmt_stack[-1].append(value_1957)
                                                                value_1958 = _Cell(value_1957)
                                                                _stmt_stack[-1].append(value_1958)
                                                                value_1959 = _Cell("input")
                                                                _stmt_stack[-1].append(value_1959)
                                                                value_1960 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1958, value_1959)
                                                                _stmt_stack[-1].append(value_1960)
                                                                value_1961 = _Cell(value_1960)
                                                                _stmt_stack[-1].append(value_1961)
                                                                value_1962 = _roots.keep(_Vector([value_1961], 1))
                                                                local_t2p_l189_8a5c294126_1962 = _roots.bind(_Cell(value_1962))
                                                            value_1964 = _roots.keep(local_t2p_l189_8a5c294126_1962)
                                                            value_1965 = value_1964
                                                        value_1966 = _Cell(value_1965)
                                                        _stmt_stack[-1].append(value_1966)
                                                        value_1967 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1967)
                                                        value_1968 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1968)
                                                        value_1969 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1952, value_1954, value_1966, value_1967, value_1968)
                                                        _stmt_stack[-1].append(value_1969)
                                                        value_1970 = _Cell(value_1969)
                                                        _stmt_stack[-1].append(value_1970)
                                                        value_1971 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1948, value_1970)
                                                    with _roots.heap.statement_context:
                                                        value_1972 = local_t2p_l188_42f5e9db0d_1945
                                                        value_1973 = _Cell(value_1972)
                                                        _stmt_stack[-1].append(value_1973)
                                                        value_1974 = local_t2p_l78_74f2c69a00_0.get()
                                                        _stmt_stack[-1].append(value_1974)
                                                        value_1975 = _Cell(value_1974)
                                                        _stmt_stack[-1].append(value_1975)
                                                        value_1976 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1975)
                                                        _stmt_stack[-1].append(value_1976)
                                                        value_1977 = _Cell(value_1976)
                                                        _stmt_stack[-1].append(value_1977)
                                                        value_1978 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1978)
                                                        value_1979 = _Cell(value_1978)
                                                        _stmt_stack[-1].append(value_1979)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1980 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_1980)
                                                                value_1981 = _Cell(value_1980)
                                                                _stmt_stack[-1].append(value_1981)
                                                                value_1982 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1981)
                                                                _stmt_stack[-1].append(value_1982)
                                                                value_1983 = _Cell(value_1982)
                                                                _stmt_stack[-1].append(value_1983)
                                                                value_1984 = _Cell("output")
                                                                _stmt_stack[-1].append(value_1984)
                                                                value_1985 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1983, value_1984)
                                                                _stmt_stack[-1].append(value_1985)
                                                                value_1986 = _Cell(value_1985)
                                                                _stmt_stack[-1].append(value_1986)
                                                                value_1987 = _roots.keep(_Vector([value_1986], 1))
                                                                local_t2p_l190_f685e4f0ec_1987 = _roots.bind(_Cell(value_1987))
                                                            value_1989 = _roots.keep(local_t2p_l190_f685e4f0ec_1987)
                                                            value_1990 = value_1989
                                                        value_1991 = _Cell(value_1990)
                                                        _stmt_stack[-1].append(value_1991)
                                                        value_1992 = _Cell("run")
                                                        _stmt_stack[-1].append(value_1992)
                                                        value_1993 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1993)
                                                        value_1994 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1977, value_1979, value_1991, value_1992, value_1993)
                                                        _stmt_stack[-1].append(value_1994)
                                                        value_1995 = _Cell(value_1994)
                                                        _stmt_stack[-1].append(value_1995)
                                                        value_1996 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1973, value_1995)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1997 = local_t2p_l187_a8ac76b31e_1941
                                                                value_1998 = _Cell(value_1997)
                                                                _stmt_stack[-1].append(value_1998)
                                                                value_1999 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1998)
                                                                _stmt_stack[-1].append(value_1999)
                                                                value_2000 = _Cell(value_1999)
                                                                _stmt_stack[-1].append(value_2000)
                                                                value_2001 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_2001)
                                                                value_2002 = _Cell(value_2001)
                                                                _stmt_stack[-1].append(value_2002)
                                                                value_2003 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2002)
                                                                _stmt_stack[-1].append(value_2003)
                                                                value_2004 = _Cell(value_2003)
                                                                _stmt_stack[-1].append(value_2004)
                                                                value_2005 = _Cell("input")
                                                                _stmt_stack[-1].append(value_2005)
                                                                value_2006 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2004, value_2005)
                                                                _stmt_stack[-1].append(value_2006)
                                                                value_2007 = _Cell(value_2006)
                                                                _stmt_stack[-1].append(value_2007)
                                                                value_2008 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2000, value_2007)
                                                                value_2009 = value_2008
                                                                value_2010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2009,))
                                                                _stmt_stack[-1].append(value_2010)
                                                                local_t2p_l191_cb775d94fb_2010 = value_2010
                                                                _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_2010)
                                                            value_2012 = local_t2p_l191_cb775d94fb_2010
                                                            value_2013 = _Cell(value_2012)
                                                            _stmt_stack[-1].append(value_2013)
                                                            value_2014 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2013)
                                                            if value_2014:
                                                                value_2016 = local_t2p_l188_42f5e9db0d_1945
                                                                value_2017 = _Cell(value_2016)
                                                                _stmt_stack[-1].append(value_2017)
                                                                value_2018 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2017)
                                                                _stmt_stack[-1].append(value_2018)
                                                                value_2019 = _Cell(value_2018)
                                                                _stmt_stack[-1].append(value_2019)
                                                                value_2020 = local_t2p_l84_b80febd6a6_9.get()
                                                                _stmt_stack[-1].append(value_2020)
                                                                value_2021 = _Cell(value_2020)
                                                                _stmt_stack[-1].append(value_2021)
                                                                value_2022 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2021)
                                                                _stmt_stack[-1].append(value_2022)
                                                                value_2023 = _Cell(value_2022)
                                                                _stmt_stack[-1].append(value_2023)
                                                                value_2024 = _Cell("output")
                                                                _stmt_stack[-1].append(value_2024)
                                                                value_2025 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2023, value_2024)
                                                                _stmt_stack[-1].append(value_2025)
                                                                value_2026 = _Cell(value_2025)
                                                                _stmt_stack[-1].append(value_2026)
                                                                value_2027 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2019, value_2026)
                                                                value_2028 = value_2027
                                                                value_2029 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2028,))
                                                                _stmt_stack[-1].append(value_2029)
                                                                value_2015 = value_2029
                                                            else:
                                                                value_2030 = local_t2p_l191_cb775d94fb_2010
                                                                value_2015 = value_2030
                                                            value_2031 = _roots.keep(value_2015)
                                                        value_2032 = _Cell(value_2031)
                                                        _stmt_stack[-1].append(value_2032)
                                                        value_2033 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2032)
                                                        if value_2033:
                                                            value_2035 = local_t2p_l83_8862fa430a_5.get()
                                                            _stmt_stack[-1].append(value_2035)
                                                            value_2034 = value_2035
                                                        else:
                                                            value_2036 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_2036)
                                                            value_2037 = _Cell(value_2036)
                                                            _stmt_stack[-1].append(value_2037)
                                                            value_2038 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_2038)
                                                            value_2039 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_2039)
                                                            value_2040 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_2037, value_2038, value_2039)
                                                            _stmt_stack[-1].append(value_2040)
                                                            value_2041 = _Cell(value_2040)
                                                            _stmt_stack[-1].append(value_2041)
                                                            value_2042 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_2042)
                                                            value_2043 = _Cell(value_2042)
                                                            _stmt_stack[-1].append(value_2043)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_2044 = local_t2p_l83_8862fa430a_5.get()
                                                                    _stmt_stack[-1].append(value_2044)
                                                                    value_2045 = _Cell(value_2044)
                                                                    _stmt_stack[-1].append(value_2045)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_2046 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_2046)
                                                                            local_t2p_l192_b4c235048b_2046 = value_2046
                                                                            _roots.scopes[-1].append(local_t2p_l192_b4c235048b_2046)
                                                                        with _roots.heap.statement_context:
                                                                            value_2048 = local_t2p_l192_b4c235048b_2046
                                                                            value_2049 = _Cell(value_2048)
                                                                            _stmt_stack[-1].append(value_2049)
                                                                            value_2050 = local_t2p_l84_b80febd6a6_9.get()
                                                                            _stmt_stack[-1].append(value_2050)
                                                                            value_2051 = _Cell(value_2050)
                                                                            _stmt_stack[-1].append(value_2051)
                                                                            value_2052 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2051)
                                                                            _stmt_stack[-1].append(value_2052)
                                                                            value_2053 = _Cell(value_2052)
                                                                            _stmt_stack[-1].append(value_2053)
                                                                            value_2054 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_2049, value_2053)
                                                                        with _roots.heap.statement_context:
                                                                            value_2055 = local_t2p_l192_b4c235048b_2046
                                                                            value_2056 = _Cell(value_2055)
                                                                            _stmt_stack[-1].append(value_2056)
                                                                            value_2057 = _Cell("input")
                                                                            _stmt_stack[-1].append(value_2057)
                                                                            value_2058 = local_t2p_l187_a8ac76b31e_1941
                                                                            value_2059 = _Cell(value_2058)
                                                                            _stmt_stack[-1].append(value_2059)
                                                                            value_2060 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2059)
                                                                            _stmt_stack[-1].append(value_2060)
                                                                            value_2061 = _Cell(value_2060)
                                                                            _stmt_stack[-1].append(value_2061)
                                                                            value_2062 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2056, value_2057, value_2061)
                                                                        with _roots.heap.statement_context:
                                                                            value_2063 = local_t2p_l192_b4c235048b_2046
                                                                            value_2064 = _Cell(value_2063)
                                                                            _stmt_stack[-1].append(value_2064)
                                                                            value_2065 = _Cell("output")
                                                                            _stmt_stack[-1].append(value_2065)
                                                                            value_2066 = local_t2p_l188_42f5e9db0d_1945
                                                                            value_2067 = _Cell(value_2066)
                                                                            _stmt_stack[-1].append(value_2067)
                                                                            value_2068 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2067)
                                                                            _stmt_stack[-1].append(value_2068)
                                                                            value_2069 = _Cell(value_2068)
                                                                            _stmt_stack[-1].append(value_2069)
                                                                            value_2070 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2064, value_2065, value_2069)
                                                                        value_2071 = local_t2p_l192_b4c235048b_2046
                                                                        value_2072 = value_2071
                                                                    value_2073 = _Cell(value_2072)
                                                                    _stmt_stack[-1].append(value_2073)
                                                                    value_2074 = _roots.keep(_Vector([value_2045, value_2073], 2))
                                                                    local_t2p_l193_447a231ebb_2074 = _roots.bind(_Cell(value_2074))
                                                                value_2076 = _roots.keep(local_t2p_l193_447a231ebb_2074)
                                                                value_2077 = value_2076
                                                            value_2078 = _Cell(value_2077)
                                                            _stmt_stack[-1].append(value_2078)
                                                            value_2079 = _Cell("clone")
                                                            _stmt_stack[-1].append(value_2079)
                                                            value_2080 = _Cell(True)
                                                            _stmt_stack[-1].append(value_2080)
                                                            value_2081 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_2041, value_2043, value_2078, value_2079, value_2080)
                                                            _stmt_stack[-1].append(value_2081)
                                                            value_2034 = value_2081
                                                        raise _Return(value_2034)
                                        value_1938()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_2082 = local_t2p_l87_b8501ed3b0_39
                                    value_2083 = value_2082 <= 19
                                    if value_2083:
                                        def value_2084():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_2085 = _Cell("original")
                                                        _stmt_stack[-1].append(value_2085)
                                                        value_2086 = _Cell(False)
                                                        _stmt_stack[-1].append(value_2086)
                                                        value_2087 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2085, value_2086)
                                                        _stmt_stack[-1].append(value_2087)
                                                        local_t2p_l194_cfeac37c04_2087 = value_2087
                                                        _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_2087)
                                                    with _roots.heap.statement_context:
                                                        value_2089 = _Cell("_cachedInner")
                                                        _stmt_stack[-1].append(value_2089)
                                                        value_2090 = _Cell(False)
                                                        _stmt_stack[-1].append(value_2090)
                                                        value_2091 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2089, value_2090)
                                                        _stmt_stack[-1].append(value_2091)
                                                        local_t2p_l195_c327a541d6_2091 = value_2091
                                                        _roots.scopes[-1].append(local_t2p_l195_c327a541d6_2091)
                                                    with _roots.heap.statement_context:
                                                        value_2093 = _Cell("rest")
                                                        _stmt_stack[-1].append(value_2093)
                                                        value_2094 = _Cell(False)
                                                        _stmt_stack[-1].append(value_2094)
                                                        value_2095 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2093, value_2094)
                                                        _stmt_stack[-1].append(value_2095)
                                                        local_t2p_l196_c7afb23433_2095 = value_2095
                                                        _roots.scopes[-1].append(local_t2p_l196_c7afb23433_2095)
                                                    with _roots.heap.statement_context:
                                                        value_2097 = local_t2p_l194_cfeac37c04_2087
                                                        value_2098 = _Cell(value_2097)
                                                        _stmt_stack[-1].append(value_2098)
                                                        value_2099 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_2099)
                                                        value_2100 = _Cell(value_2099)
                                                        _stmt_stack[-1].append(value_2100)
                                                        value_2101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2100)
                                                        _stmt_stack[-1].append(value_2101)
                                                        value_2102 = _Cell(value_2101)
                                                        _stmt_stack[-1].append(value_2102)
                                                        value_2103 = _Cell("getter")
                                                        _stmt_stack[-1].append(value_2103)
                                                        value_2104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2102, value_2103)
                                                        _stmt_stack[-1].append(value_2104)
                                                        value_2105 = _Cell(value_2104)
                                                        _stmt_stack[-1].append(value_2105)
                                                        value_2106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2098, value_2105)
                                                    with _roots.heap.statement_context:
                                                        value_2107 = local_t2p_l84_b80febd6a6_9.get()
                                                        _stmt_stack[-1].append(value_2107)
                                                        value_2108 = _Cell(value_2107)
                                                        _stmt_stack[-1].append(value_2108)
                                                        value_2109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2108)
                                                        _stmt_stack[-1].append(value_2109)
                                                        value_2110 = _Cell(value_2109)
                                                        _stmt_stack[-1].append(value_2110)
                                                        value_2111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_2110)
                                                        _stmt_stack[-1].append(value_2111)
                                                        local_t2p_l197_205f8a75d2_2111 = value_2111
                                                        _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_2111)
                                                    with _roots.heap.statement_context:
                                                        value_2113 = local_t2p_l195_c327a541d6_2091
                                                        value_2114 = _Cell(value_2113)
                                                        _stmt_stack[-1].append(value_2114)
                                                        value_2115 = local_t2p_l197_205f8a75d2_2111
                                                        value_2116 = _Cell(value_2115)
                                                        _stmt_stack[-1].append(value_2116)
                                                        value_2117 = _Cell("_cachedInner")
                                                        _stmt_stack[-1].append(value_2117)
                                                        value_2118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2116, value_2117)
                                                        _stmt_stack[-1].append(value_2118)
                                                        value_2119 = _Cell(value_2118)
                                                        _stmt_stack[-1].append(value_2119)
                                                        value_2120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2114, value_2119)
                                                    with _roots.heap.statement_context:
                                                        value_2121 = local_t2p_l196_c7afb23433_2095
                                                        value_2122 = _Cell(value_2121)
                                                        _stmt_stack[-1].append(value_2122)
                                                        value_2123 = local_t2p_l197_205f8a75d2_2111
                                                        value_2124 = _Cell(value_2123)
                                                        _stmt_stack[-1].append(value_2124)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_2125 = "_cachedInner"
                                                                value_2126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2125,))
                                                                value_2127 = _Cell(value_2126)
                                                                value_2128 = _Vector([value_2127], 1)
                                                                local_t2p_l198_da5bf2b888_2128 = _roots.bind(_Cell(value_2128))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_2130 = _roots.keep(local_t2p_l198_da5bf2b888_2128)
                                                            value_2131 = value_2130
                                                        value_2132 = _Cell(value_2131)
                                                        _stmt_stack[-1].append(value_2132)
                                                        value_2133 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd(state, value_2124, value_2132)
                                                        _stmt_stack[-1].append(value_2133)
                                                        value_2134 = _Cell(value_2133)
                                                        _stmt_stack[-1].append(value_2134)
                                                        value_2135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2122, value_2134)
                                                    with _roots.heap.statement_context:
                                                        value_2136 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_2136)
                                                        value_2137 = _Cell(value_2136)
                                                        _stmt_stack[-1].append(value_2137)
                                                        value_2138 = _Cell("clone")
                                                        _stmt_stack[-1].append(value_2138)
                                                        value_2139 = _Cell("clone")
                                                        _stmt_stack[-1].append(value_2139)
                                                        value_2140 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_2137, value_2138, value_2139)
                                                        _stmt_stack[-1].append(value_2140)
                                                        value_2141 = _Cell(value_2140)
                                                        _stmt_stack[-1].append(value_2141)
                                                        value_2142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_2142)
                                                        value_2143 = _Cell(value_2142)
                                                        _stmt_stack[-1].append(value_2143)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_2144 = local_t2p_l83_8862fa430a_5.get()
                                                                _stmt_stack[-1].append(value_2144)
                                                                value_2145 = _Cell(value_2144)
                                                                _stmt_stack[-1].append(value_2145)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_2146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_2146)
                                                                        local_t2p_l199_7c77063e68_2146 = value_2146
                                                                        _roots.scopes[-1].append(local_t2p_l199_7c77063e68_2146)
                                                                    with _roots.heap.statement_context:
                                                                        value_2148 = local_t2p_l199_7c77063e68_2146
                                                                        value_2149 = _Cell(value_2148)
                                                                        _stmt_stack[-1].append(value_2149)
                                                                        value_2150 = local_t2p_l196_c7afb23433_2095
                                                                        value_2151 = _Cell(value_2150)
                                                                        _stmt_stack[-1].append(value_2151)
                                                                        value_2152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2151)
                                                                        _stmt_stack[-1].append(value_2152)
                                                                        value_2153 = _Cell(value_2152)
                                                                        _stmt_stack[-1].append(value_2153)
                                                                        value_2154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_2149, value_2153)
                                                                    with _roots.heap.statement_context:
                                                                        value_2155 = local_t2p_l199_7c77063e68_2146
                                                                        value_2156 = _Cell(value_2155)
                                                                        _stmt_stack[-1].append(value_2156)
                                                                        value_2157 = _Cell("getter")
                                                                        _stmt_stack[-1].append(value_2157)
                                                                        value_2158 = _Cell("getter")
                                                                        _stmt_stack[-1].append(value_2158)
                                                                        value_2159 = _Cell(0.0)
                                                                        _stmt_stack[-1].append(value_2159)
                                                                        value_2160 = _Cell("() => run(original())")
                                                                        _stmt_stack[-1].append(value_2160)
                                                                        value_2161 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_2161)
                                                                        value_2162 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_2162)
                                                                        value_2163 = local_t2p_l78_74f2c69a00_0.get()
                                                                        _stmt_stack[-1].append(value_2163)
                                                                        value_2164 = _Cell(value_2163)
                                                                        _stmt_stack[-1].append(value_2164)
                                                                        value_2165 = local_t2p_l194_cfeac37c04_2087
                                                                        value_2166 = _Cell(value_2165)
                                                                        _stmt_stack[-1].append(value_2166)
                                                                        def value_2167(capture0, capture1):
                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                return fn____npm_cache_packages_e149b34141797f1bdf_949687500f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                            def clone():
                                                                                value_2168 = capture0.get()
                                                                                value_2169 = _Cell(value_2168)
                                                                                value_2170 = capture1.get()
                                                                                value_2171 = _Cell(value_2170)
                                                                                return value_2167(value_2169, value_2171)
                                                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_949687500f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_949687500f), (state, capture0, capture1,))
                                                                        value_2172 = _roots.keep(value_2167(value_2164, value_2166))
                                                                        value_2173 = _Cell(value_2172)
                                                                        _stmt_stack[-1].append(value_2173)
                                                                        value_2174 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2158, value_2159, value_2160, value_2161, value_2162, value_2173)
                                                                        _stmt_stack[-1].append(value_2174)
                                                                        value_2175 = _Cell(value_2174)
                                                                        _stmt_stack[-1].append(value_2175)
                                                                        value_2176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_2156, value_2157, value_2175)
                                                                    value_2177 = local_t2p_l199_7c77063e68_2146
                                                                    value_2178 = value_2177
                                                                value_2179 = _Cell(value_2178)
                                                                _stmt_stack[-1].append(value_2179)
                                                                value_2180 = _roots.keep(_Vector([value_2145, value_2179], 2))
                                                                local_t2p_l200_41909c15b8_2180 = _roots.bind(_Cell(value_2180))
                                                            value_2182 = _roots.keep(local_t2p_l200_41909c15b8_2180)
                                                            value_2183 = value_2182
                                                        value_2184 = _Cell(value_2183)
                                                        _stmt_stack[-1].append(value_2184)
                                                        value_2185 = _Cell("clone")
                                                        _stmt_stack[-1].append(value_2185)
                                                        value_2186 = _Cell(True)
                                                        _stmt_stack[-1].append(value_2186)
                                                        value_2187 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_2141, value_2143, value_2184, value_2185, value_2186)
                                                        _stmt_stack[-1].append(value_2187)
                                                        raise _Return(value_2187)
                                        value_2084()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_2188 = local_t2p_l87_b8501ed3b0_39
                                    value_2189 = value_2188 <= 20
                                    if value_2189:
                                        pass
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
                                    value_2190 = local_t2p_l87_b8501ed3b0_39
                                    value_2191 = value_2190 <= 21
                                    if value_2191:
                                        pass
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
                                    value_2192 = local_t2p_l87_b8501ed3b0_39
                                    value_2193 = value_2192 <= 22
                                    if value_2193:
                                        pass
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
                                    value_2194 = local_t2p_l87_b8501ed3b0_39
                                    value_2195 = value_2194 <= 23
                                    if value_2195:
                                        pass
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
                                    value_2196 = local_t2p_l87_b8501ed3b0_39
                                    value_2197 = value_2196 <= 24
                                    if value_2197:
                                        pass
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
                                    value_2198 = local_t2p_l87_b8501ed3b0_39
                                    value_2199 = value_2198 <= 25
                                    if value_2199:
                                        pass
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
                                    value_2200 = local_t2p_l87_b8501ed3b0_39
                                    value_2201 = value_2200 <= 26
                                    if value_2201:
                                        pass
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
                                    value_2202 = local_t2p_l87_b8501ed3b0_39
                                    value_2203 = value_2202 <= 27
                                    if value_2203:
                                        pass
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
                                    value_2204 = local_t2p_l87_b8501ed3b0_39
                                    value_2205 = value_2204 <= 28
                                    if value_2205:
                                        pass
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
                                    value_2206 = local_t2p_l87_b8501ed3b0_39
                                    value_2207 = value_2206 <= 29
                                    if value_2207:
                                        pass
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
                                    value_2208 = local_t2p_l87_b8501ed3b0_39
                                    value_2209 = value_2208 <= 30
                                    if value_2209:
                                        pass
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
                                    value_2210 = local_t2p_l87_b8501ed3b0_39
                                    value_2211 = value_2210 <= 31
                                    if value_2211:
                                        pass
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
                                    value_2212 = local_t2p_l87_b8501ed3b0_39
                                    value_2213 = value_2212 <= 32
                                    if value_2213:
                                        pass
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
                                    value_2214 = local_t2p_l87_b8501ed3b0_39
                                    value_2215 = value_2214 <= 33
                                    if value_2215:
                                        pass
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
                                    value_2216 = local_t2p_l87_b8501ed3b0_39
                                    value_2217 = value_2216 <= 34
                                    if value_2217:
                                        pass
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
                                    value_2218 = local_t2p_l87_b8501ed3b0_39
                                    value_2219 = value_2218 <= 35
                                    if value_2219:
                                        pass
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
                                    value_2220 = local_t2p_l87_b8501ed3b0_39
                                    value_2221 = value_2220 <= 36
                                    if value_2221:
                                        pass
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
                                    value_2222 = local_t2p_l87_b8501ed3b0_39
                                    value_2223 = value_2222 <= 37
                                    if value_2223:
                                        pass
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
                                    value_2224 = local_t2p_l87_b8501ed3b0_39
                                    value_2225 = value_2224 <= 38
                                    if value_2225:
                                        pass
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
                                    value_2226 = local_t2p_l87_b8501ed3b0_39
                                    value_2227 = value_2226 <= 39
                                    if value_2227:
                                        def value_2228():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            _stmt_stack.append([])
                                            try:
                                                value_2229 = local_t2p_l83_8862fa430a_5.get()
                                                _stmt_stack[-1].append(value_2229)
                                                raise _Return(value_2229)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_2228()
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
                                    value_2230 = local_t2p_l87_b8501ed3b0_39
                                    value_2231 = value_2230 <= 40
                                    if value_2231:
                                        def value_2232():
                                            nonlocal local_t2p_l87_b8501ed3b0_39
                                            _stmt_stack.append([])
                                            try:
                                                _stmt_stack.append([])
                                                try:
                                                    value_2233 = local_t2p_l85_d19e62c43f_13.get()
                                                    _stmt_stack[-1].append(value_2233)
                                                    value_2234 = _Cell(value_2233)
                                                    _stmt_stack[-1].append(value_2234)
                                                    value_2235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2234)
                                                    _stmt_stack[-1].append(value_2235)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_2236 = local_t2p_l83_8862fa430a_5.get()
                                                    _stmt_stack[-1].append(value_2236)
                                                    raise _Return(value_2236)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_2232()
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
                            except _Thrown as value_42:
                                if value_42.type_key == "_exception_1cb6dc765af0b4":
                                    with _roots.heap.scope_context:
                                        local_t2p_l201_6cec617665_2236 = _roots.bind(_Cell(value_42.value))
                                else:
                                    raise
                        except BaseException as value_42:
                            value_41 = value_42
                        if not isinstance(value_41, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_41):
                                    pass
                            except BaseException as value_42:
                                value_41 = value_42
                        if value_41 is not None:
                            raise value_41
            _stmt_stack.append([])
            try:
                value_2238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2238)
                raise _Return(value_2238)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, local_t2p_l204_5d2babe075_2, local_t2p_l205_1523613f66_3, local_t2p_l206_5d7f623191_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b655ece97b = True
    with state._heap.frame(state, (local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, local_t2p_l204_5d2babe075_2, local_t2p_l205_1523613f66_3, local_t2p_l206_5d7f623191_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l202_29620d5fd4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l206_5d7f623191_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l203_4e0e49947a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l204_5d2babe075_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l205_1523613f66_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l206_5d7f623191_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_7d466daf62(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f(state, local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1, local_t2p_l209_724b6680cc_2, local_t2p_l210_0f00f135c2_3, local_t2p_l211_804722c2e7_4, local_t2p_l212_c44a312e45_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f = True
    with state._heap.frame(state, (local_t2p_l207_f203ca8f52_0, local_t2p_l208_22c452a454_1, local_t2p_l209_724b6680cc_2, local_t2p_l210_0f00f135c2_3, local_t2p_l211_804722c2e7_4, local_t2p_l212_c44a312e45_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("h")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l213_82c75efeee_9 = value_9
                _roots.scopes[-1].append(local_t2p_l213_82c75efeee_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l213_82c75efeee_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l207_f203ca8f52_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l211_804722c2e7_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("_zod")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("def")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("type")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_14, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l213_82c75efeee_9
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    value_35 = local_t2p_l213_82c75efeee_9
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = local_t2p_l211_804722c2e7_4.get()
                            value_42 = _Cell(value_41)
                            value_43 = local_t2p_l212_c44a312e45_5.get()
                            value_44 = _Cell(value_43)
                            value_45 = _Vector([value_42, value_44], 2)
                            local_t2p_l214_0cab2ba1c0_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l214_0cab2ba1c0_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell("h")
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell(True)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_49, value_50, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_34 = value_52
                else:
                    value_53 = local_t2p_l211_804722c2e7_4.get()
                    _stmt_stack[-1].append(value_53)
                    value_34 = value_53
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d02779f199 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d02779f199(state, local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, local_t2p_l219_02df5149c4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d02779f199"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02779f199, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02779f199:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d02779f199 = True
    with state._heap.frame(state, (local_t2p_l215_d22d0faa12_0, local_t2p_l216_8c17a7d239_1, local_t2p_l217_b4ca42f6f8_2, local_t2p_l218_d0778f7314_3, local_t2p_l219_02df5149c4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l215_d22d0faa12_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l219_02df5149c4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l216_8c17a7d239_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l217_b4ca42f6f8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l219_02df5149c4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l219_02df5149c4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = fn____npm_cache_packages_e149b34141797f1bdf_73d8162f5f(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_28203d1140 = False
def fn____npm_cache_packages_e149b34141797f1bdf_28203d1140(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_28203d1140"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_28203d1140, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_28203d1140:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_28203d1140 = True
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l221_d6c300ab65_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_29d37be136(state, value_6, value_8, value_10, value_15, value_20)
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

def fn____npm_cache_packages_e149b34141797f1bdf_b12c2d861f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b12c2d861f"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a = False
def fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ddc633d24a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_visit_js:274")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("visit")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function visit(schema, fnOrHandlers) {\n    const fn = typeof fnOrHandlers === \"function\"\n        ? fnOrHandlers\n        : (node, rewritten) => {\n            // A union of handlers isn't callable with one argument; handler `K` only ever sees kind `K`.\n            const h = fnOrHandlers[node._zod.def.type];\n            return h ? h(node, rewritten) : node;\n        };\n    const cache = new Map();\n    function run(s) {\n        const cached = cache.get(s);\n        if (cached === RESOLVING) {\n            // Non-lazy cycle. Defer to parse time, when the cache holds the finished node.\n            return new schemas.$ZodLazy({\n                type: \"lazy\",\n                getter: () => cache.get(s),\n            });\n        }\n        if (cached !== undefined)\n            return cached;\n        cache.set(s, RESOLVING);\n        const inner = mapInner(s);\n        const mapped = fn(inner, inner !== s);\n        cache.set(s, mapped);\n        return mapped;\n    }\n    function mapInner(s) {\n        const def = s._zod.def;\n        const kind = def.type;\n        switch (kind) {\n            case \"object\": {\n                const oldShape = def.shape;\n                const keys = Object.keys(oldShape);\n                let changed = false;\n                const newShape = {};\n                for (const k of keys) {\n                    const mapped = run(oldShape[k]);\n                    if (mapped !== oldShape[k])\n                        changed = true;\n                    newShape[k] = mapped;\n                }\n                let newCatchall = def.catchall;\n                if (def.catchall) {\n                    newCatchall = run(def.catchall);\n                    if (newCatchall !== def.catchall)\n                        changed = true;\n                }\n                return changed ? clone(s, { ...def, shape: newShape, catchall: newCatchall }) : s;\n            }\n            case \"array\": {\n                const mapped = run(def.element);\n                return mapped === def.element ? s : clone(s, { ...def, element: mapped });\n            }\n            case \"tuple\": {\n                const oldItems = def.items;\n                let changed = false;\n                const newItems = [];\n                for (const item of oldItems) {\n                    const mapped = run(item);\n                    if (mapped !== item)\n                        changed = true;\n                    newItems.push(mapped);\n                }\n                let newRest = def.rest;\n                if (def.rest) {\n                    newRest = run(def.rest);\n                    if (newRest !== def.rest)\n                        changed = true;\n                }\n                return changed ? clone(s, { ...def, items: newItems, rest: newRest }) : s;\n            }\n            case \"record\":\n            case \"map\": {\n                const newKey = run(def.keyType);\n                const newVal = run(def.valueType);\n                return newKey === def.keyType && newVal === def.valueType\n                    ? s\n                    : clone(s, { ...def, keyType: newKey, valueType: newVal });\n            }\n            case \"set\": {\n                const newVal = run(def.valueType);\n                return newVal === def.valueType ? s : clone(s, { ...def, valueType: newVal });\n            }\n            case \"union\": {\n                const oldOptions = def.options;\n                let changed = false;\n                const newOptions = [];\n                for (const opt of oldOptions) {\n                    const mapped = run(opt);\n                    if (mapped !== opt)\n                        changed = true;\n                    newOptions.push(mapped);\n                }\n                return changed ? clone(s, { ...def, options: newOptions }) : s;\n            }\n            case \"intersection\": {\n                const newLeft = run(def.left);\n                const newRight = run(def.right);\n                return newLeft === def.left && newRight === def.right\n                    ? s\n                    : clone(s, { ...def, left: newLeft, right: newRight });\n            }\n            case \"optional\":\n            case \"nullable\":\n            case \"default\":\n            case \"prefault\":\n            case \"catch\":\n            case \"readonly\":\n            case \"nonoptional\":\n            case \"promise\":\n            case \"success\": {\n                const newInner = run(def.innerType);\n                return newInner === def.innerType ? s : clone(s, { ...def, innerType: newInner });\n            }\n            case \"pipe\": {\n                const newIn = run(def.in);\n                const newOut = run(def.out);\n                return newIn === def.in && newOut === def.out ? s : clone(s, { ...def, in: newIn, out: newOut });\n            }\n            case \"function\": {\n                const newInput = run(def.input);\n                const newOutput = run(def.output);\n                return newInput === def.input && newOutput === def.output\n                    ? s\n                    : clone(s, { ...def, input: newInput, output: newOutput });\n            }\n            case \"lazy\": {\n                // Invoking the getter here would trip the cycle check, so lazy nodes always re-clone.\n                const original = def.getter;\n                // Drop the memo, or it shadows the new getter forever.\n                const { _cachedInner, ...rest } = def;\n                return clone(s, { ...rest, getter: () => run(original()) });\n            }\n            // A leaf by choice: `parts` are regex fragments, not data positions.\n            case \"template_literal\":\n            // Leaves.\n            case \"string\":\n            case \"number\":\n            case \"int\":\n            case \"boolean\":\n            case \"bigint\":\n            case \"symbol\":\n            case \"undefined\":\n            case \"null\":\n            case \"void\":\n            case \"never\":\n            case \"any\":\n            case \"unknown\":\n            case \"date\":\n            case \"nan\":\n            case \"enum\":\n            case \"literal\":\n            case \"file\":\n            case \"transform\":\n            case \"custom\":\n                return s;\n            default: {\n                // A new built-in kind becomes a compile error here; unknown user kinds fall through.\n                kind;\n                return s;\n            }\n        }\n    }\n    return run(schema);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_28203d1140(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_28203d1140, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_28203d1140), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_167f497019 = False
def fn____npm_cache_packages_e149b34141797f1bdf_167f497019(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_167f497019"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_167f497019, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_167f497019:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_167f497019 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b8cd29bc1f), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a3e74b5edb), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_64a59593ac.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b872af7ec5), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2f6b691850), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_111df876cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_111df876cd(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_111df876cd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_111df876cd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_111df876cd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_111df876cd = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("RESOLVING")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a = False
def fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_037dda4f8a = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_bcc274116c(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bcc274116c"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_167f497019(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
