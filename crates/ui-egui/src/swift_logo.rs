//! SwiftPDF's own artwork.

use egui::{Response, vec2};

/// The SwiftPDF logo (`assets/brand/swift-logo.png`), `size` points square. The PNG is decoded once
/// and kept as a texture; if it cannot be decoded the space stays empty.
pub fn swift_logo(ui: &mut egui::Ui, size: f32) -> Response {
    const LOGO_PNG: &[u8] = include_bytes!("../../../assets/brand/swift-logo.png");
    let id = egui::Id::new("swiftpdf-logo-texture");
    let cached: Option<Option<egui::TextureHandle>> = ui.ctx().data(|d| d.get_temp(id));
    let texture = cached.unwrap_or_else(|| {
        let decoded = decode_logo(LOGO_PNG).map(|image| ui.ctx().load_texture("swiftpdf-logo", image, egui::TextureOptions::LINEAR));
        ui.ctx().data_mut(|d| d.insert_temp(id, decoded.clone()));
        decoded
    });
    match texture {
        Some(texture) => ui.add(egui::Image::new(&texture).fit_to_exact_size(vec2(size, size)).alt_text("SwiftPDF logo")),
        None => ui.allocate_response(vec2(size, size), egui::Sense::hover()),
    }
}

/// The logo's pixels as an egui image, or `None` when the embedded PNG is not an 8-bit RGBA image.
fn decode_logo(bytes: &[u8]) -> Option<egui::ColorImage> {
    let mut reader = png::Decoder::new(std::io::Cursor::new(bytes)).read_info().ok()?;
    let mut buffer = vec![0u8; reader.output_buffer_size()?];
    let info = reader.next_frame(&mut buffer).ok()?;
    if info.color_type != png::ColorType::Rgba || info.bit_depth != png::BitDepth::Eight {
        return None;
    }
    let size = [usize::try_from(info.width).ok()?, usize::try_from(info.height).ok()?];
    Some(egui::ColorImage::from_rgba_unmultiplied(size, buffer.get(..info.buffer_size())?))
}
