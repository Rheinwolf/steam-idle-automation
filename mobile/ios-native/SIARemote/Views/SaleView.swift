import SwiftUI

extension Sale {
    /// Where the sale stands, in the same words as on the PC.
    var line: String {
        var out = [t("sp_state", done.formatted(), total.formatted())]
        if held { out.append(t("sp_held")) } else {
            switch why {
            case "full": out.append(t("sp_full", (open ?? 0).formatted(), limit.formatted()))
            case "rest": out.append(t("sp_rest", fmtTimer(next)))
            case "pause": out.append(t("sp_next", fmtTimer(next)))
            default: break
            }
        }
        if left > 0 { out.append(t("sp_left", fmtSpan(left))) }
        return out.joined(separator: " · ")
    }
}

/// v3.2.5: only while the PC sells the inventory. The phone slows it down, pauses or ends it; it never starts or confirms anything.
struct SaleCard: View {
    @Environment(AppModel.self) private var model
    var sale: Sale

    var body: some View {
        DetailCard(title: t("sp_sale")) {
            Text(sale.line).font(.subheadline)
            ProgressView(value: Double(min(sale.done, sale.total)), total: Double(max(1, sale.total)))
            if model.can("sale_pace") {
                HStack {
                    VStack(alignment: .leading, spacing: 2) {
                        Text(t("sp_title")).font(.subheadline.weight(.semibold))
                        Text(every(sale.pause)).font(.subheadline).foregroundStyle(.secondary)
                    }
                    Spacer()
                    step("minus", sale.faster)
                    step("plus", sale.slower)
                }
            }
            HStack {
                let hold = sale.held ? "sale_go_on" : "sale_hold"
                if model.can(hold) { wide(t(sale.held ? "sp_go_on" : "sp_hold"), hold) }
                if model.can("sale_stop") { wide(t("stop"), "sale_stop") }
            }
        }
    }

    private func every(_ seconds: Double) -> String { t("sp_every", seconds.formatted()) }

    private func step(_ icon: String, _ to: Int?) -> some View {
        Button { if let to { Task { await model.action("sale_pace", ["seconds": to]) } } } label: { Image(systemName: icon).frame(width: 28, height: 28) }
            .buttonStyle(.bordered).buttonBorderShape(.circle)
            .disabled(to == nil)
            .accessibilityLabel(to.map { every(Double($0)) } ?? "")
    }

    private func wide(_ text: String, _ name: String) -> some View {
        Button { Task { await model.action(name) } } label: { Text(text).frame(maxWidth: .infinity) }.buttonStyle(.bordered)
    }
}
