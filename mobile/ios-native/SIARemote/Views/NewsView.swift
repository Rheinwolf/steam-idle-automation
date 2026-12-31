import SwiftUI

/// Patch notes and news of the own games (v3.2.4). The PC collects them, the iPhone only asks the PC.
struct NewsView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var appid = 0, name = ""

    private var one: Bool { appid > 0 }

    var body: some View {
        let news = model.news, ask = model.newsAsk
        ScrollView {
            LazyVStack(spacing: 8) {
                chips
                if let news {
                    Text(t("nw_sum", news.total.formatted(), news.unread.formatted())).font(.footnote).foregroundStyle(Color.soft)
                        .frame(maxWidth: .infinity, alignment: .leading)
                    ForEach(news.items) { p in
                        NavigationLink(value: Route.post(p)) { NewsRow(post: p, one: one) }.buttonStyle(.plain)
                    }
                    if news.items.count < news.total { // seen = the end is near; the button stays for when the PC did not answer
                        if model.newsBusy { ProgressView().padding() } else {
                            Button(t("load_more")) { model.moreNews() }.siaButton(d).padding().onAppear { if !model.newsFailed { model.moreNews() } }
                        }
                    }
                    if news.items.isEmpty, one, news.error.isEmpty, ask == NewsAsk(appid: appid) { note(t("nw_none")) }
                    if news.items.isEmpty, !one, news.asked == 0 { note(t("nw_empty")) }
                    if !one || !news.error.isEmpty, !news.line.isEmpty { note(news.line) }
                    if !one { buttons(news) }
                } else if model.newsBusy { ProgressView().padding(40) }
            }
            .padding()
        }
        .searchable(text: Binding(get: { model.newsAsk.words }, set: { set(\.words, $0) }), prompt: t("search_hint"))
        .refreshable { await model.loadNews() }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(one && !name.isEmpty ? name : t("nw_title"))
        .navigationBarTitleDisplayMode(.inline)
        .task(id: appid) { model.showNews(model.newsAsk.appid == appid ? model.newsAsk : NewsAsk(appid: appid)) }
        .task(id: news?.running == true) {
            while !Task.isCancelled {
                try? await Task.sleep(for: .seconds(model.news?.running == true ? 3 : 30))
                if !Task.isCancelled, !model.newsBusy { await model.loadNews() } // never in the way of the next piece
            }
        }
    }

    private func set<V>(_ key: WritableKeyPath<NewsAsk, V>, _ value: V) {
        var ask = model.newsAsk
        ask[keyPath: key] = value
        model.showNews(ask)
    }

    private var chips: some View {
        let ask = model.newsAsk, views = ["all", "patch", "news"] + (model.news?.press == true ? ["press"] : [])
        return VStack(spacing: 4) {
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) { ForEach(views, id: \.self) { v in chip(t("nw_\(v)"), ask.view == v) { set(\.view, v) } } }.padding(.vertical, 4)
            }
            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 8) {
                    chip(t("nw_unread"), ask.unread) { set(\.unread, !ask.unread) }
                    if !one { chip(t("nw_stars"), ask.stars) { set(\.stars, !ask.stars) } }
                }
                .padding(.vertical, 4)
            }
        }
    }

    private func chip(_ text: String, _ on: Bool, _ tap: @escaping () -> Void) -> some View {
        Button { Haptics.tap(model.prefs); tap() } label: {
            Text(text).font(.subheadline.weight(on ? .bold : .regular)).padding(.horizontal, 14).padding(.vertical, 8).foregroundStyle(on ? d.accent : .primary)
        }
        .buttonStyle(.plain)
        .siaCapsule(d, tint: on ? d.accent : nil)
        .accessibilityAddTraits(on ? .isSelected : [])
    }

    private func note(_ text: String) -> some View {
        Text(text).font(.footnote).foregroundStyle(Color.soft).frame(maxWidth: .infinity, alignment: .leading).padding(.top, 6)
    }

    private func buttons(_ news: NewsPage) -> some View {
        HStack(spacing: 10) {
            if model.can("game_toggle") {
                Button { Haptics.tap(model.prefs); model.lookForNews() } label: { Text(t("nw_look")).frame(maxWidth: .infinity) }.siaButton(d).disabled(news.running)
            }
            Button { Haptics.tap(model.prefs); model.readAllNews() } label: { Text(t("nw_read_all")).frame(maxWidth: .infinity) }.siaButton(d).disabled(news.unread == 0)
        }
        .padding(.top, 6)
    }
}

private struct NewsRow: View {
    @Environment(\.design) private var d
    var post: NewsPost
    var one: Bool

    var body: some View {
        HStack(alignment: .top, spacing: 12) {
            if !one { GameArt(urls: SteamArt.wide(post.appid), name: post.game).frame(width: 92, height: 43).clipShape(RoundedRectangle(cornerRadius: 8)) }
            VStack(alignment: .leading, spacing: 3) {
                Text("\(post.date.formatted(date: .abbreviated, time: .omitted)) · \(t("nw_\(post.kind)"))").font(.caption).foregroundStyle(Color.soft)
                Text(post.title).font(.subheadline.weight(post.read ? .regular : .semibold)).lineLimit(3).multilineTextAlignment(.leading)
                if !one { Text((post.star ? "★ " : "") + post.game).font(.caption).foregroundStyle(Color.soft).lineLimit(1) }
            }
            Spacer(minLength: 0)
            if !post.read { Circle().fill(d.accent).frame(width: 9, height: 9).padding(.top, 4).accessibilityLabel(t("nw_unread")) }
        }
        .padding(12).contentShape(Rectangle())
        .siaCard(d, radius: 16)
    }
}

/// One post, as plain text.
struct PostView: View {
    @Environment(AppModel.self) private var model
    @Environment(\.design) private var d
    var first: NewsPost
    @State private var text: NewsText?
    @State private var busy = true

    var body: some View {
        let p = model.news?.items.first { $0.id == first.id } ?? first
        ScrollView {
            VStack(alignment: .leading, spacing: 12) {
                Text(text?.post.title ?? p.title).font(.title2.weight(.bold))
                Text([p.date.formatted(date: .long, time: .omitted), t("nw_\(p.kind)"), p.source].filter { !$0.isEmpty }.joined(separator: " · "))
                    .font(.footnote).foregroundStyle(Color.soft)
                ForEach(Array(blocks(p).enumerated()), id: \.offset) { _, b in block(b) }
                if busy { Label { Text(t("nw_loading")) } icon: { ProgressView() }.font(.footnote).foregroundStyle(Color.soft) }
                else if let text, text.blocks.isEmpty { Text(t("nw_no_text")).font(.footnote).foregroundStyle(Color.soft) }
                else if text?.cut == true { Text(t("nw_cut")).font(.footnote).foregroundStyle(Color.soft) }
                if model.openId != Demo.id, let url = p.url { Link(destination: url) { Label(t("nw_web"), systemImage: "safari").frame(maxWidth: .infinity) }.siaButton(d) }
                if model.can("game_toggle") {
                    Button { Haptics.tap(model.prefs); model.starNews(p.appid, !p.star) } label: {
                        Label(t(p.star ? "nw_unstar" : "nw_star"), systemImage: p.star ? "star.slash" : "star").frame(maxWidth: .infinity)
                    }
                    .siaButton(d)
                }
                Button { Haptics.tap(model.prefs); model.readNews(p, !p.read) } label: {
                    Label(t(p.read ? "nw_mark_unread" : "nw_mark_read"), systemImage: p.read ? "envelope.badge" : "envelope.open").frame(maxWidth: .infinity)
                }
                .siaButton(d)
            }
            .textSelection(.enabled)
            .padding().frame(maxWidth: .infinity, alignment: .leading)
        }
        .scrollContentBackground(.hidden)
        .background { PageBackdrop() }
        .navigationTitle(p.game)
        .navigationBarTitleDisplayMode(.inline)
        .task(id: first.id) {
            text = await model.newsPost(first.appid, first.id)
            busy = false
            if let text, text.opens, !text.post.read { model.readNews(first) }
        }
    }

    private func blocks(_ p: NewsPost) -> [NewsText.Block] { text?.blocks ?? (p.text.isEmpty ? [] : [.init(kind: "p", text: p.text)]) }

    @ViewBuilder private func block(_ b: NewsText.Block) -> some View {
        switch b.kind {
        case "h": Text(b.text).font(.title3.weight(.semibold)).padding(.top, 6)
        case "li": HStack(alignment: .firstTextBaseline, spacing: 10) { Text("•"); Text(b.text) }.padding(.leading, 8)
        case "q": Text(b.text).foregroundStyle(Color.soft).padding(.leading, 16)
        default: Text(b.text)
        }
    }
}
