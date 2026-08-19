module backend_soc_top #(
    parameter int W = 32,
    parameter int TILES = 4,
    parameter int TILE_W = $clog2(TILES)
) (
    input  logic              clk,
    input  logic              rst_n,
    input  logic              job_valid,
    input  logic [TILE_W-1:0] job_tile,
    input  logic [2:0]        job_op,
    input  logic [W-1:0]      job_a,
    input  logic [W-1:0]      job_b,
    input  logic [3:0]        job_dst,
    output logic              result_valid,
    output logic [W-1:0]      result,
    input  logic              dma_start,
    input  logic [7:0]        dma_length,
    output logic              dma_busy,
    output logic              dma_done,
    output logic [W-1:0]      dma_checksum
);
    logic [TILES-1:0] tile_req;
    logic [TILES-1:0] tile_valid;
    logic [W-1:0] tile_data [0:TILES-1];
    integer k;

    always_comb begin
        tile_req = '0;
        if (job_valid)
            tile_req[job_tile] = 1'b1;

        result_valid = 1'b0;
        result = '0;
        for (k = 0; k < TILES; k = k + 1) begin
            if (tile_valid[k]) begin
                result_valid = 1'b1;
                result = tile_data[k];
            end
        end
    end

    genvar g;
    generate
        for (g = 0; g < TILES; g = g + 1) begin : GEN_TILE
            localparam logic [W-1:0] TILE_ID = g;
            backend_compute_tile #(.W(W), .RF_DEPTH(16)) u_tile (
                .clk       (clk),
                .rst_n     (rst_n),
                .req_valid (tile_req[g]),
                .req_op    (job_op),
                .req_a     (job_a ^ TILE_ID),
                .req_b     (job_b + TILE_ID),
                .req_dst   (job_dst),
                .resp_valid(tile_valid[g]),
                .resp_data (tile_data[g])
            );
        end
    endgenerate

    backend_dma #(.W(W), .CW(8)) u_dma (
        .clk      (clk),
        .rst_n    (rst_n),
        .start    (dma_start),
        .length   (dma_length),
        .busy     (dma_busy),
        .done     (dma_done),
        .checksum (dma_checksum)
    );
endmodule
